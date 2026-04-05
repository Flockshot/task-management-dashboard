from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Sequence

from app.models import Task
from app.api.tasks.schemas import TaskCreate, TaskUpdate
from app.core.exceptions import TaskNotFoundException
from app.api.projects.service import get_project

async def get_task(db: AsyncSession, project_id: int, task_id: int, owner_id: int) -> Task:
    project = await get_project(db, project_id, owner_id)
    
    result = await db.execute(select(Task).filter(Task.id == task_id, Task.project_id == project.id))
    db_task = result.scalars().first()
    if not db_task:
        raise TaskNotFoundException()
    
    return db_task

async def get_tasks(db: AsyncSession, project_id: int, owner_id: int, limit: int = 100, offset: int = 0) -> Sequence[Task]:
    await get_project(db, project_id, owner_id)
    
    result = await db.execute(
        select(Task)
        .filter(Task.project_id == project_id)
        .offset(offset).limit(limit)
    )
    return result.scalars().all()

async def create_task(db: AsyncSession, project_id: int, owner_id: int, task_in: TaskCreate) -> Task:
    project = await get_project(db, project_id, owner_id)
    db_task = Task(**task_in.model_dump(), project_id=project.id)
    db.add(db_task)
    await db.commit()
    await db.refresh(db_task)
    return db_task

async def update_task(db: AsyncSession, project_id: int, task_id: int, owner_id: int, task_in: TaskUpdate) -> Task:
    db_task = await get_task(db, project_id, task_id, owner_id)
    
    update_data = task_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)
        
    await db.commit()
    await db.refresh(db_task)
    return db_task

async def delete_task(db: AsyncSession, project_id: int, task_id: int, owner_id: int):
    db_task = await get_task(db, project_id, task_id, owner_id)
        
    await db.delete(db_task)
    await db.commit()
