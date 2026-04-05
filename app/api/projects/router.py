from fastapi import APIRouter
from typing import List

from app.api.deps import SessionDep, CurrentUser
from app.api.projects.schemas import Project as ProjectSchema, ProjectCreate, ProjectUpdate
from app.api.projects.service import get_projects, create_project, update_project, delete_project, get_project

router = APIRouter(prefix="/api/projects", tags=["projects"])

@router.get("/", response_model=List[ProjectSchema])
async def get_projects_endpoint(db: SessionDep, current_user: CurrentUser, limit: int = 100, offset: int = 0):
    return await get_projects(db, current_user.id, limit, offset)

@router.get("/{project_id}", response_model=ProjectSchema)
async def get_project_endpoint(project_id: int, db: SessionDep, current_user: CurrentUser):
    return await get_project(db, project_id, current_user.id)

@router.post("/", response_model=ProjectSchema)
async def create_project_endpoint(project: ProjectCreate, db: SessionDep, current_user: CurrentUser):
    return await create_project(db, project, current_user.id)

@router.patch("/{project_id}", response_model=ProjectSchema)
async def update_project_endpoint(project_id: int, project: ProjectUpdate, db: SessionDep, current_user: CurrentUser):
    return await update_project(db, project_id, current_user.id, project)

@router.delete("/{project_id}")
async def delete_project_endpoint(project_id: int, db: SessionDep, current_user: CurrentUser):
    await delete_project(db, project_id, current_user.id)
    return {"message": "Project deleted successfully"}
