from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio

from app.pipeline.orchestrator import Orchestrator

app = FastAPI()
orchestrator = Orchestrator()


@app.get("/")
async def health_check():
    return {"status": "Agentic AI system is running"}


@app.post("/run-task")
async def run_task(task: str):
    """
    Accepts a complex user task and streams progress updates.
    """

    async def event_stream():
        yield "Starting task execution...\n"
        await asyncio.sleep(0.5)

        yield "Planning task...\n"
        await asyncio.sleep(0.5)

        result = await orchestrator.execute(task)

        yield "Final output:\n"
        yield result["final_output"]

    return StreamingResponse(event_stream(), media_type="text/plain")
