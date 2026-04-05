from pydantic import BaseModel, Field
from typing import Optional

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, description="Task title cannot be empty")
    description: Optional[str] = None
    status: Optional[str] = "To Do"

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class Task(TaskBase):
    id: int
    project_id: int
    
    class Config:
        from_attributes = True
