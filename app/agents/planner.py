from app.agents.base import BaseAgent
import asyncio


class PlannerAgent(BaseAgent):
    """
    PlannerAgent breaks a complex task into multiple steps.
    """

    async def run(self, input_data: dict) -> dict:
        task = input_data.get("task")

        # Simulate planning delay
        await asyncio.sleep(1)

        steps = [
            {"step_id": 1, "content": f"Understand the task: {task}"},
            {"step_id": 2, "content": "Analyze requirements"},
            {"step_id": 3, "content": "Generate final output"},
        ]

        return {"steps": steps}
