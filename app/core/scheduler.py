import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.core.logger import log

scheduler = AsyncIOScheduler()

def run_task_wrapper(task_name: str, func):
    async def wrapper():
        log.info(f"▶ Running task: {task_name}")
        try:
            await func()
            log.info(f"✔ Task completed: {task_name}")
        except Exception as e:
            log.error(f"❌ Task failed: {task_name} | {e}")

    return wrapper

def start_scheduler():
    scheduler.start()
    log.info("⏱️ Scheduler started.")
