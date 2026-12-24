from fastapi import FastAPI

app = FastAPI(
    title="Docker Multi-Stage Backend",
    description="Practice project for Docker multi-stage builds",
    version="1.0.0"
)

tasks = [
    {"id": 1, "title": "Learn Docker", "completed": False},
    {"id": 2, "title": "Learn Multi-Stage Builds", "completed": False},
    {"id": 3, "title": "Create Docker User", "completed": True}
]


@app.get("/")
def home():
    return {"message": "Welcome to Docker Multi-Stage Backend"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}