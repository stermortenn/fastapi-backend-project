from pydantic import BaseModel, ConfigDict
from typing import List


# ---------- TASK ----------

class TaskBase(BaseModel):
    title: str


class TaskCreate(TaskBase):
    project_id: int


class TaskUpdate(TaskBase):
    pass


class Task(TaskBase):
    id: int
    project_id: int

    model_config = ConfigDict(from_attributes=True)


# ---------- PROJECT ----------

class ProjectBase(BaseModel):
    name: str


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(ProjectBase):
    pass


class Project(ProjectBase):
    id: int
    tasks: List[Task] = []

    model_config = ConfigDict(from_attributes=True)