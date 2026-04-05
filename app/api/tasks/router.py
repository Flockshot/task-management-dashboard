from fastapi import APIRouter
from typing import List

from app.api.deps import SessionDep, CurrentUser
from app.api.tasks.schemas import Task as TaskSchema, TaskCreate, TaskUpdate
from app.api.tasks.service import get_tasks, create_task, update_task, delete_task, get_task

router = APIRouter(prefix="/api/projects/{project_id}/tasks", tags=["tasks"])

@router.get("/", response_model=List[TaskSchema])
async def get_tasks_endpoint(project_id: int, db: SessionDep, current_user: CurrentUser, limit: int = 100, offset: int = 0):
    return await get_tasks(db, project_id, current_user.id, limit, offset)

@router.get("/{task_id}", response_model=TaskSchema)
async def get_task_endpoint(project_id: int, task_id: int, db: SessionDep, current_user: CurrentUser):
    return await get_task(db, project_id, task_id, current_user.id)

@router.post("/", response_model=TaskSchema)
async def create_task_endpoint(project_id: int, task: TaskCreate, db: SessionDep, current_user: CurrentUser):
    return await create_task(db, project_id, current_user.id, task)

@router.patch("/{task_id}", response_model=TaskSchema)
async def update_task_endpoint(project_id: int, task_id: int, task: TaskUpdate, db: SessionDep, current_user: CurrentUser):
    return await update_task(db, project_id, task_id, current_user.id, task)

@router.delete("/{task_id}")
async def delete_task_endpoint(project_id: int, task_id: int, db: SessionDep, current_user: CurrentUser):
    await delete_task(db, project_id, task_id, current_user.id)
    return {"message": "Task deleted successfully"}
