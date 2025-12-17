from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.models.task import Task
from app.utils.db import get_db
from app.services.task_service import schedule_task

router = APIRouter()

@router.post("/create")
async def create_task(
    name: str,
    schedule: int,
    plugin: str,
    db: AsyncSession = Depends(get_db),
):
    task = Task(name=name, schedule=schedule, plugin=plugin)
    db.add(task)
    await db.commit()
    await db.refresh(task)

    await schedule_task(task, db)
    return {"message": "Task created", "task_id": task.id}

@router.get("/")
async def list_tasks(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Task))
    return result.scalars().all()

@router.delete("/{task_id}")
async def delete_task(task_id: int, db: AsyncSession = Depends(get_db)):
    task = await db.get(Task, task_id)
    await db.delete(task)
    await db.commit()
    return {"message": "Task deleted"}
