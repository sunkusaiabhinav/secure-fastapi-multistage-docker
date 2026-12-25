"""FastAPI application for managing simple tasks."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Docker Multi-Stage Backend",
    description="Practice project for Docker multi-stage builds",
    version="1.0.0",
)


class TaskCreate(BaseModel):
    """Validate incoming task creation requests."""

    title: str = Field(min_length=1, max_length=100)


class Task(BaseModel):
    """Represent a task."""

    id: int
    title: str
    completed: bool = False


tasks: list[Task] = [
    Task(id=1, title="Learn Docker"),
    Task(id=2, title="Learn Multi-Stage Builds"),
]


@app.get("/")
def home() -> dict[str, str]:
    """Return the welcome message."""
    return {"message": "Welcome to Docker Multi-Stage Backend"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return application health status."""
    return {"status": "healthy"}


@app.get("/tasks", response_model=list[Task])
def get_tasks() -> list[Task]:
    """Return all available tasks."""
    return tasks


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task_data: TaskCreate) -> Task:
    """Create and return a new task."""
    next_id = max((task.id for task in tasks), default=0) + 1

    new_task = Task(
        id=next_id,
        title=task_data.title,
    )

    tasks.append(new_task)

    return new_task
