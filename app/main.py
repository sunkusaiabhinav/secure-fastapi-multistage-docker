"""
FastAPI application for managing tasks.

Provides endpoints to create, retrieve, and monitor tasks.
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Docker Multi-Stage Backend",
    description="Practice project for Docker multi-stage builds",
    version="1.0.0",
)


class TaskCreate(BaseModel):
    """Validate the data provided when creating a new task."""

    title: str = Field(
        min_length=1,
        max_length=100,
        description="Title of the task",
    )


class Task(BaseModel):
    """Represent a task with its ID, title, and completion status."""

    id: int
    title: str
    completed: bool = False


tasks: list[Task] = [
    Task(id=1, title="Learn Docker"),
    Task(id=2, title="Learn Multi-Stage Builds"),
]


@app.get("/")
def home() -> dict[str, str]:
    """Return the welcome message for the application."""
    return {"message": "Welcome to Docker Multi-Stage Backend"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """Check whether the application is running."""
    return {"status": "healthy"}


@app.get("/tasks", response_model=list[Task])
def get_tasks() -> list[Task]:
    """Retrieve all available tasks."""
    return tasks


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task_data: TaskCreate) -> Task:
    """
    Create a new task.

    Generate a unique task ID, save the task, and return it.
    """
    next_id = max((task.id for task in tasks), default=0) + 1

    new_task = Task(
        id=next_id,
        title=task_data.title,
    )

    tasks.append(new_task)

    return new_task
