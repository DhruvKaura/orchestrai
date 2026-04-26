# OrchestrAI

OrchestrAI is an AI-powered workflow automation engine that converts natural language into structured actions and executes them asynchronously using a queue-based architecture.

---

## Overview

OrchestrAI allows users to submit tasks in plain English.  
These tasks are processed by an LLM, transformed into structured workflows, and executed by background workers.

---

## Architecture
Client → FastAPI → Redis Queue → Worker → LLM → Action Handler → Database → Dashboard

---

## Key Features

- Asynchronous job processing using Redis
- Worker-based execution system
- LLM-driven decision making (Ollama)
- Multi-step workflow execution
- Action validation and retry mechanism
- Google Sheets integration
- JWT-based authentication
- Live dashboard for monitoring jobs

---

## Example

### Input

Convert hello to uppercase and save it to a sheet


### LLM Output
```json
{
  "steps": [
    {
      "action": "uppercase",
      "text": "hello"
    },
    {
      "action": "sheet_append",
      "sheet": "Sales",
      "row": ["HELLO", 1]
    }
  ]
}
```
## Execution Flow

- API receives request
- Job pushed to Redis queue
- Worker processes job
- LLM generates structured workflow
- Actions executed sequentially
- Result stored in database and shown in dashboard

---

## Tech Stack
- FastAPI
- PostgreSQL
- Redis
- Docker
- SQLAlchemy
- Jinja2
- JWT Authentication
- Ollama (LLM)

---

## Getting Started

###  Clone repository

```
git clone https://github.com/YOUR_USERNAME/orchestrai.git
cd orchestrai
```

### Run with Docker

```
docker compose up --build
```
---

## Environment Vartiables
Create a .env file

```
DATABASE_URL=postgresql://user:password@db:5432/ai_sheets
REDIS_URL=redis://redis:6379
```
---

## Project Structure

```
app/
├── api/
├── core/
├── models/
├── services/
├── workers/
├── templates/
```

---

## Dashboard
Access job monitoring UI:

```
http://localhost:8000/jobs/dashboard
```

---

## What This Project Demonstrates 

- Distributed system design
- Async job processing
- Queue-worker architecture
- LLM integration in backend systems
- Workflow orchestration
- External API integration
