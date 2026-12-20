from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(
    title="ProjectFlow API",
    version="0.1.0",
    description="Initial API scaffold. Demo records are in-memory and are not persistent."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["*"],
)

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    project: str = Field(default="Personal workspace", max_length=120)
    priority: Literal["Low", "Medium", "High"] = "Medium"

class TaskOut(TaskCreate):
    id: int
    status: Literal["To do", "In progress", "Review", "Done"] = "To do"

tasks: list[TaskOut] = [
    TaskOut(id=1, title="Map the first user journey", project="Product discovery", priority="High", status="In progress"),
    TaskOut(id=2, title="Create the component inventory", project="Design system", priority="Medium", status="To do"),
]

@app.get("/health")
def health():
    return {"status": "ok", "service": "projectflow-api", "mode": "demo"}

@app.get("/api/v1/tasks", response_model=list[TaskOut])
def list_tasks():
    return tasks

@app.post("/api/v1/tasks", response_model=TaskOut, status_code=201)
def create_task(payload: TaskCreate):
    task = TaskOut(id=max((item.id for item in tasks), default=0) + 1, **payload.model_dump())
    tasks.append(task)
    return task

@app.patch("/api/v1/tasks/{task_id}", response_model=TaskOut)
def update_task(task_id: int, status: Literal["To do", "In progress", "Review", "Done"]):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            updated = task.model_copy(update={"status": status})
            tasks[index] = updated
            return updated
    raise HTTPException(status_code=404, detail="Task not found")
