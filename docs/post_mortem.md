# Post-Mortem: Agentic AI System for Multi-Step Tasks

## Overview

This document reflects on the development of the Agentic AI System, highlighting key challenges, design trade-offs, and areas for improvement. The goal of this post-mortem is to demonstrate thoughtful system evaluation and learning from real implementation decisions.

---

## 1. Scaling Issue Encountered

### Issue: Centralized Orchestrator Bottleneck

The initial design relies on a single orchestrator instance to manage task execution and agent coordination. While this approach simplifies control flow and debugging, it introduces a scalability limitation.

As concurrent requests increase, the orchestrator becomes a bottleneck, as it must:
- Manage task lifecycle
- Dispatch work to agents
- Stream responses to users

### Impact
- Limited throughput under high concurrency
- Increased latency for long-running tasks

### Mitigation (Future Work)
- Introduce multiple orchestrator workers
- Use Redis queues to distribute tasks across workers
- Separate orchestration and execution layers

---

## 2. Design Decision to Revisit

### Decision: Sequential Agent Execution

In the current implementation, agents are executed sequentially (Planner → Analyzer → Writer). This design improves clarity and predictability but sacrifices performance.

### Why It Was Chosen
- Easier debugging
- Clear traceability of execution steps
- Reduced complexity during initial development

### What I Would Change
- Execute independent agent steps in parallel using asyncio task groups
- Allow partial overlap of analysis and writing phases

This would significantly improve performance for complex or large-scale tasks.

---

## 3. Trade-Offs Made During Development

### Simplicity vs. Performance
- Prioritized readability and maintainability over maximum throughput
- Avoided premature optimization

### Manual Control vs. Framework Automation
- Chose manual batching and orchestration instead of black-box agent frameworks
- Gained fine-grained control and transparency at the cost of additional implementation effort

### Local Development vs. Production Readiness
- Focused on a local, reproducible setup
- Deferred containerization and cloud-native deployment for future iterations

---

## 4. Key Learnings

- Agent boundaries are critical for scalability and maintainability
- Async pipelines require careful error handling and retries
- Streaming responses greatly improve user experience for long-running tasks
- Message queues are essential for decoupling and future scalability

---

## 5. Conclusion

This project reinforced the importance of deliberate architectural choices when building agentic AI systems. While the current system meets all functional and technical requirements, it also provides a strong foundation for future scaling, parallel execution, and production deployment.

