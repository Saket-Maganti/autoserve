from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.task import Task
from app.services.plugin_loader import load_plugin
from app.core.logger import log

async def execute_task(task: Task, db: AsyncSession):
    try:
        task.status = "running"
        await db.commit()

        plugin_func = load_plugin(task.plugin)
        await plugin_func()

        task.status = "success"
        task.last_run = datetime.utcnow()
        task.logs += f"\n✔ Ran at {task.last_run}"

    except Exception as e:
        task.status = "failed"
        task.logs += f"\n❌ Error: {str(e)}"
        log.error(e)

    finally:
        await db.commit()
