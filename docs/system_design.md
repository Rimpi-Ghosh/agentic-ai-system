# System Design: Agentic AI System for Multi-Step Tasks

## 1. Overview

This project implements an **agentic AI system** capable of handling complex, multi-step user tasks by coordinating multiple specialized agents.  
Instead of treating a task as a single monolithic request, the system decomposes it into smaller steps and executes them asynchronously, while streaming progress updates back to the user.

The goal of this system is to simulate **real-world LLM post-training workflows**, where tasks require planning, analysis, execution, and robustness against failures.

---

## 2. Problem Statement

Traditional AI pipelines often process tasks sequentially in a tightly coupled manner, making them:
- Hard to scale
- Difficult to debug
- Slow to respond to users

This project addresses these issues by:
- Breaking tasks into multiple steps
- Assigning each step to a dedicated agent
- Using asynchronous orchestration and message queues
- Streaming partial progress to the user

---

## 3. High-Level Architecture

**Flow:**

User → FastAPI Endpoint → Orchestrator → Agents → Redis Queue → Streaming Response

**Key Components:**
- **FastAPI**: API layer and streaming interface
- **Orchestrator**: Coordinates agents and manages task lifecycle
- **Agents**: Planner, Analyzer, Writer
- **Redis**: Message queue for decoupled communication
- **Async Pipeline**: Enables non-blocking execution and streaming

---

## 4. Agent-Based Architecture

Each agent has a **single, well-defined responsibility**, following separation of concerns.

### 4.1 BaseAgent
- Abstract base class
- Enforces a common async interface (`run`)
- Ensures consistency across all agents

### 4.2 PlannerAgent
**Responsibility:**
- Understand the user task
- Break it into smaller executable steps

**Output:**
- Structured list of steps describing what needs to be done

---

### 4.3 AnalyzerAgent
**Responsibility:**
- Analyze each step
- Validate requirements and context
- Prepare information needed for execution

---

### 4.4 WriterAgent
**Responsibility:**
- Generate the final output based on analyzed steps
- Combine intermediate results into a coherent response

---

## 5. Orchestration & Async Pipeline

The **Orchestrator** is the central controller of the system.

### Key Responsibilities:
- Accept incoming tasks
- Dispatch work to agents
- Handle retries and failures
- Stream progress updates to the client

### Why Async?
- Prevents blocking during long-running tasks
- Allows multiple requests to be handled concurrently
- Enables real-time streaming of partial results

---

## 6. Message Queue (Redis)

Redis is used as a lightweight message queue to:
- Decouple task production and consumption
- Enable future horizontal scaling
- Improve fault tolerance

### Queue Operations:
- `enqueue_task`: Push tasks into the queue
- `dequeue_task`: Pull tasks for processing

Using Redis ensures that:
- Tasks are not lost
- Processing can be distributed across workers in future versions

---

## 7. Streaming Responses

The system streams progress updates using FastAPI’s streaming responses.

### Benefits:
- Immediate feedback to users
- Better user experience for long-running tasks
- Transparency into internal execution stages

Example streamed messages:
- “Starting task execution…”
- “Planning task…”
- “Final output…”

---

## 8. Retry & Failure Handling

Failures are handled using a custom async retry mechanism.

### Strategy:
- Retry failed async operations up to a configurable limit
- Introduce delays between retries
- Fail gracefully if retries are exhausted

This improves:
- System resilience
- Reliability in real-world environments

---

## 9. Manual Batching Logic

To avoid overloading agents and external systems:
- Tasks are processed in controlled batches
- Execution is explicitly managed instead of relying on black-box frameworks

This provides:
- Better control over resource usage
- Predictable system behavior

---

## 10. Scalability Considerations

While the current implementation runs on a single instance, the architecture supports scaling by:
- Adding multiple Redis-backed workers
- Running multiple orchestrators
- Distributing agents across services
- Introducing priority queues per agent type

---

## 11. Technology Stack

- **Python 3.12**
- **FastAPI**
- **Redis**
- **AsyncIO**
- **Uvicorn**

---

## 12. Conclusion

This system demonstrates a practical, production-oriented approach to building agentic AI pipelines.  
It emphasizes modularity, scalability, observability, and resilience — key requirements for real-world AI systems.

