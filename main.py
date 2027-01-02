# importing fastapi and BaseModel , HTTPException 

from fastapi import FastAPI , HTTPException
from pydantic import BaseModel

# creating object for fastapi 
app = FastAPI()

# creating the basemodel that define the data  & what will be the structure of incoming data  
class TaskCreate(BaseModel):
    title: str | None = None

class update_data(BaseModel):
    title: str | None = None
    done: bool | None = None
    
# creatnig the task list to store all the tasks 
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

# creating  the home page endpoint for dispaling info 
@app.get("/")
def task_api():
    return {
        "name": "Task API",
        "version": "1.0" ,
        "endpoints": ["/tasks"]
    }

# displaing all tasks
@app.get("/tasks")
def all_tasks():
    return tasks

# to get a paticular task using id 
@app.get("/tasks/{task_id}")
def tasks_id(task_id :int):
    for task in tasks:
        if task_id == task["id"]:
            return task

# for invalid task 
    raise HTTPException(
        status_code=404,
        detail= f"task {task_id} not found"
    )

# getting the new task that  the user enter 
@app.post("/tasks" , status_code= 201)
def post_tasks(new_data:TaskCreate):
    id_list = []
    for task in tasks:
       id_list.append(task["id"])
    updated_id = max(id_list) + 1

#storing the newly entered entery in variable as a dict
    new_task = {
            "id": updated_id , 
            "title": new_data.title ,
            "done": False
        }
# making sure that the data user entring is valid 
    if new_data.title is None or new_data.title == "":
        raise HTTPException(
        status_code=400,
        detail="Title is required"
        )
# now adding the new entry into the list of all tasks 
    tasks.append(new_task)
    return new_task

# creating the put endpoint for updating the title and done 
@app.put("/tasks/{task_id}")
def update_task(new: update_data , task_id : int):
    if new.title is None and new.done is None:
        raise HTTPException(
            status_code=400,
            detail="400 Bad Request"
            )

    for task in tasks:
        if task_id == task["id"]:
            if new.title is not None:
                task["title"] = new.title
            if new.done is not None:
                task["done"] = new.done
            return task

    raise HTTPException(
        status_code=404,
        detail= "id not found"
        )

# display page health
@app.get("/health")
def health_monitoring():
    return {"status": "ok"}