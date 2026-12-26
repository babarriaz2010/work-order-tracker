# AI Work Order Tracker

A FastAPI service for managing IT work orders with SQLite persistence and AI-assisted summarization, technician assignment and priority classification using Google Gemini.

## Features

- Create work orders and retrieve individual orders or the complete list.
- Track status and priority.
- Summarize technical descriptions using an LLM.
- Assign a technician based on predefined skills and update priority.
- Validate request data and structured AI assignments with Pydantic.

## Tech stack

Python, FastAPI, Pydantic, Google GenAI SDK, python-dotenv and SQLite.

## Setup

Use Python 3.10 or newer. From this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install "fastapi[standard]" google-genai python-dotenv
```

Set your own Gemini API key in a local `.env` file:

```dotenv
GOOGLE_API_KEY=your_api_key_here
```

Start the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn api:app --reload
```

The database schema is initialized during startup. Open Swagger UI at http://127.0.0.1:8000/docs.

## API endpoints

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/task-order` | List work orders |
| POST | `/task-order` | Create a work order |
| GET | `/task-order/{order_id}` | Retrieve an order |
| PATCH | `/task-order/{order_id}/status` | Update status |
| POST | `/task-order/{order_id}/summarize` | Generate an AI summary |
| POST | `/task-order/{order_id}/assign` | Assign technician and update priority |

### Create a work order

Send this JSON to `POST /task-order`:

```json
{
  "title": "Office network outage",
  "description": "The office cannot connect to the network. Check the router and DNS.",
  "status": "new",
  "priority": "high"
}
```

Use the returned ID to request a summary or assignment. Valid statuses are `new`, `in_progress`, `completed` and `cancelled`. Valid priorities are `low`, `medium`, `high` and `critical`.

## Project structure

| File | Purpose |
| --- | --- |
| `api.py` | Endpoints, data models, and Gemini integration |
| `config.py` | SQLite connection and schema initialization |
| `work_orders.db` | Local persistent work orders |
| `.env` | Local API configuration (do not commit) |

## Limitations

AI assignments are saved immediately without human approval. The service has no authentication, access control, audit trail, technician availability tracking or automated retry logic. A standalone priority update endpoint and deletion are not implemented. Before production use, add authorization, human approval for critical decisions, privacy controls and model evaluation.

Never commit actual API keys or private work order data.
