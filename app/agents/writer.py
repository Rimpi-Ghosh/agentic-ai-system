from app.agents.base import BaseAgent
import asyncio


class WriterAgent(BaseAgent):
    """
    WriterAgent is responsible for generating the final response
    based on analyzed steps.
    """

    async def run(self, input_data: dict) -> dict:
        analyzed_steps = input_data.get("analyzed_steps", [])

        # Simulate async generation time
        await asyncio.sleep(1)

        final_output = "Final Response:\n"

        for step in analyzed_steps:
            final_output += f"- {step.get('analysis')}\n"

        return {
            "final_output": final_output
        }
