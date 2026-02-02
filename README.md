# Agentic AI System for Multi-Step Tasks

## 📌 Overview

This project implements an **Agentic AI System** capable of handling complex, multi-step tasks by coordinating multiple specialized agents.  
The system is designed to simulate real-world AI workflows where tasks require planning, analysis, execution, and reliability under asynchronous conditions.

The project focuses on **agent boundaries, async orchestration, message queues, streaming responses, and failure handling**, aligned with modern AI system design principles.

---

## 🎯 Problem Statement

Design and implement an agentic AI system that:
- Accepts a complex user task
- Breaks it into multiple steps
- Assigns steps to specialized agents
- Uses async pipelines or message queues
- Streams partial responses to the user

---

## 🧠 System Architecture

**High-Level Flow:**

User → FastAPI → Orchestrator → Agents → Redis Queue → Streaming Response

### Key Components:
- **FastAPI** – API layer and streaming responses
- **Orchestrator** – Coordinates agents and task lifecycle
- **PlannerAgent** – Decomposes tasks into steps
- **AnalyzerAgent** – Analyzes requirements and context
- **WriterAgent** – Generates final output
- **Redis** – Message queue for decoupled communication
- **AsyncIO** – Non-blocking execution
- **Retry Logic** – Failure handling and resilience

---

## 🧩 Agents & Responsibilities

| Agent | Responsibility |
|------|---------------|
| PlannerAgent | Breaks the user task into smaller steps |
| AnalyzerAgent | Analyzes steps and validates requirements |
| WriterAgent | Produces the final structured output |

Each agent follows a common abstract interface to ensure consistency and scalability.

---

## ⚙️ Technology Stack

- Python 3.12
- FastAPI
- Redis
- AsyncIO
- Uvicorn

---

## 🚀 Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone <your-github-repo-link>
cd agentic-ai-system
```
### 2️⃣Create & activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```
### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
### 4️⃣ Start Redis (WSL / Linux)
```bash
redis-server
```
Verify Redis:
```bash
redis-cli ping
```
Expected output:
```bash
PONG
```

### 5️⃣ Run the application
```bash
uvicorn app.main:app --reload
```
### 🧪 API Usage

Open Swagger UI:
```bash
http://127.0.0.1:8000/docs
```
Example Request
Open Swagger UI:
```bash
POST /run-task
Input: Explain agentic AI systems
```

### Example Behavior
- Streams intermediate progress updates (e.g., planning, analysis)
- Returns a final generated response
- Operates asynchronously without blocking the server

---

## 🔁 Failure Handling

The system includes explicit failure-handling mechanisms to ensure robustness:
- Async retry logic for transient failures
- Graceful error handling to prevent system crashes
- Redis-backed message queue to avoid task loss

These mechanisms improve system reliability in real-world execution environments.

---

## 📈 Scalability Considerations

The architecture supports future scalability through:
- Redis-based task decoupling
- Ability to add multiple orchestrators or workers
- Clear agent boundaries enabling distributed execution
- Non-blocking async pipelines for high concurrency

---

## 📄 Documentation

- `docs/system_design.md` – Detailed architecture and design rationale
- `docs/post_mortem.md` – Scaling issues, design trade-offs, and lessons learned

---

## 🎥 Demo & Explanation Video

A **3–5 minute explanation video** is provided with the submission, covering:
- Overall system architecture
- Agent responsibilities and orchestration
- Async execution and streaming responses
- Scalability and failure handling considerations

---

## ✅ Conclusion

This project demonstrates a production-oriented approach to building agentic AI systems with emphasis on modular design, asynchronous orchestration, scalability, and resilience.  
It reflects real-world engineering trade-offs and aligns with modern AI system design principles.
