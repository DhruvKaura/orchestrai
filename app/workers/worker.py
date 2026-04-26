import time
import requests
import json
from sqlalchemy.orm import Session

from app.core.redis_client import redis_client
from app.core.database import SessionLocal
from app.models.job import Job
from app.services.action_handler import handle_action
from app.services.validator import validate_action

from app.utils.retry import retry



OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
MODEL_NAME = "llama3"


def call_llm(prompt: str) -> str:
    system_prompt = f"""
You are an AI workflow engine.

You MUST return ONLY valid JSON.

Allowed actions:
- explain
- uppercase
- reverse
- sheet_append

Return workflow in this format:

{{
  "steps": [
    {{
      "action": "uppercase",
      "text": "hello"
    }},
    {{
      "action": "sheet_append",
      "sheet": "Sales",
      "row": ["HELLO", 1]
    }}
  ]
}}

Rules:
- ALWAYS return "steps" array
- Each step must follow correct structure
- No extra text outside JSON

User prompt: {prompt}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": system_prompt,
            "stream": False
        },
        timeout=20
    )

    response.raise_for_status()
    data = response.json()

    return data.get("response", "").strip()


def process_job(job_id: int):
    db: Session = SessionLocal()

    try:
        job = db.query(Job).filter(Job.id == job_id).first()

        if not job:
            print(f"Job {job_id} not found")
            return

        print(f"\n--- Processing job {job_id} ---")

        job.status = "processing"
        db.commit()

        # 🔥 Call LLM
        raw_result = call_llm(job.prompt)
        print("RAW LLM OUTPUT:", raw_result)

        try:
            parsed = json.loads(raw_result)
            print("PARSED JSON:", parsed)

            # 🔁 fallback if LLM returns single action
            if "steps" not in parsed:
                parsed = {"steps": [parsed]}

            steps = parsed.get("steps", [])

            if not steps:
                raise Exception("No steps found in workflow")
            
            context = {}

            results = []

        

            for step in steps:
                print("Executing step:", step)

                if "text" not in step and "last_result" in context:
                    step["text"] = context["last_result"]

                # ✅ validate each step
                validate_action(step)

                # 🔥 execute action
                result = retry(lambda: handle_action(step))
                print("STEP RESULT:", result)

                context["last_result"] = result

                results.append(result)

            job.result = json.dumps(results)
            job.status = "completed"

        except json.JSONDecodeError:
            print("JSON parsing failed")
            job.result = raw_result
            job.status = "completed"

        except Exception as action_error:
            print("Action execution error:", action_error)
            job.result = str(action_error)
            job.status = "failed"

        db.commit()

        print(f"Completed job {job_id}")

    except Exception as e:
        print(f"Critical error processing job {job_id}: {e}")

        job = db.query(Job).filter(Job.id == job_id).first()
        if job:
            job.status = "failed"
            job.result = str(e)
            db.commit()

    finally:
        db.close()


def start_worker():
    print("Worker started")

    while True:
        try:
            job_data = redis_client.brpop("job_queue", timeout=5)

            if job_data:
                _, job_id = job_data
                process_job(int(job_id))
            else:
                time.sleep(1)

        except Exception as e:
            print(f"Worker loop error: {e}")
            time.sleep(2)