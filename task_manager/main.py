from dataclasses import asdict
from fastapi import FastAPI, HTTPException

from models import Task
from schemas import TaskCreate, TaskUpdate, TaskResponse

app = FastAPI()

dataset: dict[int, Task] = {}


@app.post("/tasks")
def create_task(task: TaskCreate) -> TaskResponse:
    data = task.model_dump()
    if data["description"] is None:
        data["description"] = "No description"

    task_id = len(dataset) + 1
    while task_id in dataset:  # in case a task was deleted before
        task_id += 1

    new_task = Task(task_id=task_id, **data)
    dataset[task_id] = new_task
    return TaskResponse(**asdict(new_task))


@app.get("/tasks")
def get_tasks() -> list[TaskResponse]:
    result = []
    for task in dataset.values():
        result.append(TaskResponse(**asdict(task)))
    return result


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in dataset:
        raise HTTPException(status_code=404, detail="Task not found")
    del dataset[task_id]
    return {"message": "Task deleted successfully"}


@app.patch("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate) -> TaskResponse:
    if task_id not in dataset:
        raise HTTPException(status_code=404, detail="Task not found")

    update_data = task.model_dump(exclude_unset=True, exclude_none=True)
    old_task = dataset[task_id]

    # task is frozen so we make a new one
    new_data = asdict(old_task)
    new_data.update(update_data)
    new_task = Task(**new_data)

    dataset[task_id] = new_task
    return TaskResponse(**asdict(new_task))
