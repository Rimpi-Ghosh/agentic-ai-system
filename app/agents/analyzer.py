from app.agents.base import BaseAgent
import asyncio


class AnalyzerAgent(BaseAgent):
    """
    AnalyzerAgent is responsible for analyzing a single task step.
    This simulates reasoning / validation / enrichment logic.
    """

    async def run(self, input_data: dict) -> dict:
        step = input_data.get("step")

        # Simulate async processing time
        await asyncio.sleep(1)

        analyzed_result = {
            "step_id": step.get("step_id"),
            "analysis": f"Analyzed content: {step.get('content')}"
        }

        return analyzed_result
