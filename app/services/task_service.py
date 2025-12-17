from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.task import Task
from app.services.task_runner import execute_task

scheduler = AsyncIOScheduler()

async def schedule_task(task: Task, db: AsyncSession):
    scheduler.add_job(
        execute_task,
        "interval",
        seconds=int(task.schedule),
        args=[task, db],
        id=str(task.id),
        replace_existing=True,
    )

def start_scheduler():
    scheduler.start()
