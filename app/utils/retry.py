import asyncio
from typing import Callable


async def retry_async(
    func: Callable,
    retries: int = 3,
    delay: float = 1.0
):
    """
    Retry an async function with delay on failure.
    """

    last_exception = None

    for attempt in range(retries):
        try:
            return await func()
        except Exception as e:
            last_exception = e
            if attempt < retries - 1:
                await asyncio.sleep(delay)

    raise last_exception
