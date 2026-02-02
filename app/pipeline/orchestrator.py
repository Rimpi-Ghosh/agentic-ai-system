import asyncio

from app.agents.planner import PlannerAgent
from app.agents.analyzer import AnalyzerAgent
from app.agents.writer import WriterAgent
from app.utils.retry import retry_async
from app.queue.redis_queue import enqueue_task, dequeue_task


class Orchestrator:
    """
    Orchestrator coordinates multiple agents asynchronously.
    """

    def __init__(self):
        self.planner = PlannerAgent("planner")
        self.analyzer = AnalyzerAgent("analyzer")
        self.writer = WriterAgent("writer")

    async def execute(self, user_task: str) -> dict:
        """
        Executes a multi-step task using multiple agents.
        """

        # Step 1: Planning
        plan = await retry_async(
            lambda: self.planner.run({"task": user_task})
        )

        steps = plan.get("steps", [])

        analyzed_steps = []

        # Step 2: Enqueue steps for analysis
        for step in steps:
            enqueue_task(step)

        # Step 3: Consume queue asynchronously
        while len(analyzed_steps) < len(steps):
            task = dequeue_task()
            if task:
                analyzed = await retry_async(
                    lambda: self.analyzer.run({"step": task})
                )
                analyzed_steps.append(analyzed)
            else:
                await asyncio.sleep(0.5)

        # Step 4: Writing final output
        final_result = await retry_async(
            lambda: self.writer.run({"analyzed_steps": analyzed_steps})
        )

        return final_result
