#hello world 
from fastapi import FastAPI , HTTPException , status 
from fastapi.responses import JSONResponse
from pydantic import BaseModel


version="1.0.0"
app=FastAPI(title="my First app",version=version, description="building endpoints for flyrank" )

tasks=[
    {"id":1,"title":"Make the health endpoint","done":True},
    {"id":2,"title":"Make the first wokrking endpoint","done":True},
    {"id":3,"title":"Make a postgres databsase","done":False}
]

class MakeTask(BaseModel):
    title : str=""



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

