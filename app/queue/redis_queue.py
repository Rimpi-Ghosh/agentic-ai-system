import redis
import json

# Create Redis client (default localhost:6379)
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

QUEUE_NAME = "agent_task_queue"


def enqueue_task(task: dict):
    """
    Push a task into Redis queue.
    """
    redis_client.rpush(QUEUE_NAME, json.dumps(task))


def dequeue_task():
    """
    Pop a task from Redis queue.
    Returns None if queue is empty.
    """
    task = redis_client.lpop(QUEUE_NAME)
    if task:
        return json.loads(task)
    return None
