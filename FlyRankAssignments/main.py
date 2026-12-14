#hello world 
from fastapi import FastAPI , HTTPException , status  , Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional


version="1.0.0"
app=FastAPI(title="my First app",version=version, description="building endpoints for flyrank" )

tasks=[
    {"id":1,"title":"Make the health endpoint","done":True},
    {"id":2,"title":"Make the first wokrking endpoint","done":True},
    {"id":3,"title":"Make a postgres databsase","done":False}
]

class MakeTask(BaseModel):
    title : str=""

class TaskUpdate(BaseModel):
    title: Optional[str]= None
    done : Optional[bool]=None
    



@app.get("/")
def hello():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }


@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/tasks")
def get_tasks():
    return {"Tasks":tasks}


@app.get("/tasks/{id}")
def get_tasks_by_id(id:int):

    if id > len(tasks):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"task {id} not found")
    task= next((t for t in tasks if t["id"]==id),None)
    if task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
    return task


@app.post("/tasks", status_code=201)
def make_taks( task:MakeTask):
    if not task.title or not task.title.strip():
        return JSONResponse(status_code=400, content={"error": "Title is missing or empty"})
    new_task={"id":len(tasks)+1, "title":task.title, "done":False}
    tasks.append(new_task)
    return tasks[-1]

@app.put("/tasks/{id}", status_code=200)
def update_task(id: int, task_update: TaskUpdate):
    # 1. Find the task
    task = next((t for t in tasks if t["id"] == id), None)
    if task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
    
    # 2. Validate: Empty body means both are None
    if task_update.title is None and task_update.done is None:
        return JSONResponse(status_code=400, content={"error": "Request body cannot be empty"})
    
    # 3. Validate: If title is provided, it can't be empty/whitespace
    if task_update.title is not None and not task_update.title.strip():
        return JSONResponse(status_code=400, content={"error": "Title cannot be empty"})

    # 4. Update the fields if they were provided
    if task_update.title is not None:
        task["title"] = task_update.title
    if task_update.done is not None:
        task["done"] = task_update.done
        
    return task


@app.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    # 1. Find the task
    task = next((t for t in tasks if t["id"] == id), None)
    if task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
    
    # 2. Remove it from the list
    tasks.remove(task)
    
    # 3. Return 204 No Content (FastAPI's Response object with no body)
    return Response(status_code=204)
