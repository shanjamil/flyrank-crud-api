from fastapi import FastAPI , HTTPException
from pydantic import BaseModel

app = FastAPI()

class TaskCreate(BaseModel):
    title: str | None = None


tasks = [
    {
        "id": 1 ,
        "title": "Home Work" ,
        "done": False 
    },
    {
        "id": 2 ,
        "title": "Play football",
        "done": False
    },
    {
        "id": 3 ,
        "title": "Eat",
        "done": True
    }
]

@app.get("/")
def task_api():
    return {
        "name": "Task API",
        "version": "1.0" ,
        "endpoints": ["/tasks"]
    }

@app.get("/tasks")
def all_tasks():
    return tasks

@app.post("/tasks" , status_code= 201)
def post_tasks(new_data:TaskCreate):
    id_list = []
    for task in tasks:
       id_list.append(task["id"])
    updated_id = max(id_list) + 1

    new_task = {
            "id": updated_id , 
            "title": new_data.title ,
            "done": False
        }

    if new_data.title is None or new_data.title == "":
        raise HTTPException(
        status_code=400,
        detail="Title is required"
        )

    tasks.append(new_task)
    return new_task

@app.get("/tasks/{task_id}")
def tasks_id(task_id :int):
    for task in tasks:
        if task_id == task["id"]:
            return task

    raise HTTPException(
        status_code=404,
        detail= f"task {task_id} not found"
    )



@app.get("/health")
def health_monitoring():
    return {"status": "ok"}