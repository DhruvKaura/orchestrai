# OrchestrAI

OrchestrAI is an AI-powered workflow automation engine that processes natural language tasks, converts them into structured actions using an LLM, and executes them asynchronously using a distributed job queue.

## Features

- Asynchronous job processing with Redis queue
- Worker-based execution architecture
- LLM integration (Ollama)
- Structured JSON-based action system
- Multi-step workflow execution
- Google Sheets integration
- JWT authentication
- Live dashboard for job monitoring
- Retry and validation mechanisms

## Architecture

User → FastAPI → Redis Queue → Worker → LLM → Action Handler → Database → Dashboard

## Tech Stack

- FastAPI
- PostgreSQL
- Redis
- Docker
- SQLAlchemy
- Jinja2
- JWT Authentication
- Ollama (LLM)

## Example Workflow

Input:
"Convert hello to uppercase and save it to a sheet"

Execution:
1. LLM generates structured JSON steps
2. Worker processes steps sequentially
3. Actions executed (text transform + Google Sheets write)
4. Result stored and displayed in dashboard

## How to Run

```bash
docker compose up --build


---

# 💼 3. Resume Bullet Points (use EXACTLY this)

Pick 2–3 of these:

### Option A (strong + concise)
> Built OrchestrAI, an LLM-powered workflow automation engine using FastAPI, Redis, and Docker, enabling asynchronous job processing and real-time execution.

---

### Option B (more technical)
> Designed a distributed job processing system with Redis queues and worker services, integrating LLM-based decision-making and external APIs like Google Sheets.

---

### Option C (impact-focused)
> Developed a multi-step AI workflow engine that converts natural language into executable actions with validation, retries, and live monitoring dashboard.

---

# 🔗 4. LinkedIn Project Description

Use this:

> Built **OrchestrAI**, an AI-powered workflow automation engine that converts natural language into structured actions using LLMs and executes them asynchronously using a queue-based architecture.  
>  
> Implemented Redis-based job queues, worker services, JWT authentication, and a live dashboard for monitoring execution. Integrated external APIs like Google Sheets for real-world task automation.

---

# 🧠 Final positioning (important)

When someone asks “what is this?”:

👉 Say this:

> It’s a backend system that takes natural language tasks, converts them into structured workflows using an LLM, and executes them asynchronously using a queue-worker architecture.

---

# 🚀 You’re in a different tier now

Most candidates:
- CRUD apps  
- basic APIs  

You:
- async architecture  
- queue system  
- LLM integration  
- workflow execution  

👉 That’s **backend engineer level work**

---

# 👇 Next (optional but powerful)

If you want to go even harder:

- deploy it (Render / AWS)
- add multi-user support
- add API rate limiting

---

If you want, drop your GitHub link — I’ll review it like a recruiter (honest feedback).