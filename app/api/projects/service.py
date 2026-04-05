from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Sequence

from app.models import Project
from app.api.projects.schemas import ProjectCreate, ProjectUpdate
from app.core.exceptions import ProjectNotFoundException

async def get_projects(db: AsyncSession, owner_id: int, limit: int = 100, offset: int = 0) -> Sequence[Project]:
    result = await db.execute(
        select(Project)
        .filter(Project.owner_id == owner_id)
        .offset(offset).limit(limit)
    )
    return result.scalars().all()

async def create_project(db: AsyncSession, project_in: ProjectCreate, owner_id: int) -> Project:
    db_project = Project(**project_in.model_dump(), owner_id=owner_id)
    db.add(db_project)
    await db.commit()
    await db.refresh(db_project)
    return db_project

async def update_project(db: AsyncSession, project_id: int, owner_id: int, project_in: ProjectUpdate) -> Project:
    db_project = await get_project(db, project_id, owner_id)
    
    update_data = project_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_project, key, value)
        
    await db.commit()
    await db.refresh(db_project)
    return db_project

async def delete_project(db: AsyncSession, project_id: int, owner_id: int):
    db_project = await get_project(db, project_id, owner_id)
    
    await db.delete(db_project)
    await db.commit()
    
async def get_project(db: AsyncSession, project_id: int, owner_id: int) -> Project:
    result = await db.execute(
        select(Project)
        .filter(Project.id == project_id, Project.owner_id == owner_id)
    )
    project = result.scalars().first()
    if not project:
        raise ProjectNotFoundException()
    return project
