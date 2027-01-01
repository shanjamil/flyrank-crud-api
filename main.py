from fastapi import FastAPI , HTTPException

app = FastAPI()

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