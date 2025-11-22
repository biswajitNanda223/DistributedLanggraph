# Distributed LangGraph (Redis + Celery + LangChain Google GenAI)

A distributed multi-agent workflow system built with FastAPI, Celery, Redis, and LangChain (Google GenAI). This project demonstrates how to orchestrate AI agents (Researcher, Summarizer, Drafter, Reviewer) in a distributed manner.

## 🚀 Overview

The system consists of a FastAPI application that dispatches workflows to Celery workers. The state is managed via LangGraph and persisted in Redis.

**Agents:**
- **Researcher:** Fetches data from arXiv and uses LLM to analyze it.
- **Summarizer:** Summarizes the research findings.
- **Drafter:** Drafts content based on the summary.
- **Reviewer:** Reviews the draft and provides feedback.

## 🏗 Architecture

```mermaid
graph TD
    Client[Client] -->|POST /start| API[FastAPI (Web)]
    API -->|Enqueue Task| Redis[(Redis Broker)]
    Redis -->|Consume Task| Worker[Celery Worker]
    Worker -->|Execute Agent| Gemini[Google Gemini API]
    Worker -->|Store State| Redis
    Client -->|GET /status| API
    API -->|Read State| Redis
```

## 🛠 Prerequisites

- **Docker & Docker Compose**
- **Google API Key**: Access to Gemini / Vertex AI.

## ⚙️ Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd DistrubutedLanggraph
    ```

2.  **Environment Configuration:**
    Create a `.env` file in the root directory:
    ```env
    GENAI_API_KEY=your_google_api_key_here
    ```

3.  **Run with Docker Compose:**
    ```bash
    docker-compose up --build
    ```

    This will start:
    - **Web API:** `http://localhost:8000`
    - **Celery Worker:** Processing tasks
    - **Flower Dashboard:** `http://localhost:5555` (Monitoring)
    - **Redis:** `localhost:6379`

## 🔌 API Endpoints

### `POST /start`
Start a new workflow.

**Request Body:**
```json
{
  "topic": "Agentic AI"
}
```

**Response:**
```json
{
  "task_id": "uuid-string",
  "status": "Processing"
}
```

### `GET /status/{task_id}`
Check the status of a workflow.

**Response:**
```json
{
  "task_id": "uuid-string",
  "status": "Success",
  "result": "..."
}
```

## 📂 Project Structure

```
DistrubutedLanggraph/
├── agents/             # Agent definitions (Researcher, Summarizer, etc.)
├── app/                # FastAPI application
├── infra/              # Infrastructure config (Celery, Redis)
├── workflows/          # LangGraph workflow definitions
├── docker-compose.yml  # Docker orchestration
├── Dockerfile          # Application container
├── requirements.txt    # Python dependencies
└── test_api.py         # Test script
```

## 🧪 Testing

You can run the included test script to verify the API:

```bash
python test_api.py
```
