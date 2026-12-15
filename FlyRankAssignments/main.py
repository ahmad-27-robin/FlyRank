#hello world 
from fastapi import FastAPI , HTTPException , status  , Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import sqlite3


version="1.0.0"
app=FastAPI(title="my First app",version=version, description="building endpoints for flyrank" )

tasks=[
    {"id":1,"title":"Make the health endpoint","done":True},
    {"id":2,"title":"Make the first wokrking endpoint","done":True},
    {"id":3,"title":"Make a postgres databsase","done":False}
]

database_name="tasks.db"

def get_db_connection():
    conn=sqlite3.connect(database_name)
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    conn=get_db_connection()
    cursor=conn.cursor()

    #create table if does not already exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS  tasks(
        id  INTEGER PRIMARY KEY AUTOINCREMENT,
        title  TEXT NOT NULL,
        done   BOOLEAN NOT NULL DEFAULT 0
        )
    ''')

    cursor.execute("SELECT COUNT (*) FROM tasks")
    count=cursor.fetchone()[0]

    if count==0:
        cursor.execute("INSERT INTO tasks (title , done) VALUES (?,?)", ("make the health endpoint",1))
        cursor.execute("INSERT INTO tasks (title , done)  VALUES(?,?)",("making a post and put endpoint",1))
        cursor.execute("INSERT INTO tasks (title , done) VALUES (?,?)",("making the postgres database",0))
        conn.commit()
    conn.close()

def row_to_dict(row):
    if row is None:
        return None
    d=dict(row)
    d["done"]= bool(d["done"])
    return d

init_db()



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
    conn=get_db_connection()
    tasks=conn.execute("SELECT * FROM tasks").fetchall()
    conn.close
    return {"Tasks":[row_to_dict(task) for task in tasks]}




@app.get("/tasks/{id}")
def get_tasks_by_id(id:int):

    if id > len(tasks):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"task {id} not found")
    conn=get_db_connection()
    task=conn.execute("SELECT * FROM tasks  WHERE id = ?",(id,)).fetchone()
    conn.close()
    # task= next((t for t in tasks if t["id"]==id),None)
    if task is None:
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
    return row_to_dict(task) 


@app.post("/tasks", status_code=201)
def make_taks( task:MakeTask):
    if not task.title or not task.title.strip():
        return JSONResponse(status_code=400, content={"error": "Title is missing or empty"})
    
    conn= get_db_connection()
    cursor=conn.execute("INSERT INTO tasks (title , done) VALUES (? , ?)",(task.title, 0))
    conn.commit()
    new_id=cursor.lastrowid
    new_task=conn.execute("SELECT * FROM tasks WHERE id=?",(new_id,)).fetchone()
    conn.close()
    return row_to_dict(new_task)


    # new_task={"id":len(tasks)+1, "title":task.title, "done":False}
    # tasks.append(new_task)
    # return tasks[-1]

@app.put("/tasks/{id}", status_code=200)
def update_task(id: int, task_update: TaskUpdate):
    # 1. Find the task
    task = next((t for t in tasks if t["id"] == id), None)
    conn=get_db_connection()
    task=conn.execute("SELECT * FROM tasks WHERE id =?",(id,)).fetchone()

    if task is None:
        conn.close()
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
    
    # 2. Validate: Empty body means both are None
    if task_update.title is None and task_update.done is None:
        conn.close()
        return JSONResponse(status_code=400, content={"error": "Request body cannot be empty"})
    
    # 3. Validate: If title is provided, it can't be empty/whitespace
    if task_update.title is not None and not task_update.title.strip():
        conn.close()
        return JSONResponse(status_code=400, content={"error": "Title cannot be empty"})

    new_title=task_update.title if task_update.title else task["title"]
    new_done= task_update.done if task_update.done else task["done"]

    conn.execute("UPDATE tasks SET title=? , done=? WHERE id=?",(new_title, new_done, id))
    conn.commit()
    updated_task=conn.execute("SELECT * FROM tasks WHERE id=?",(id,)).fetchone()
    result=row_to_dict(updated_task)
    conn.close()
    return row_to_dict(updated_task)



    # 4. Update the fields if they were provided
    if task_update.title is not None:
        cursor=conn.execute("INSERT INTO tasks (title) VALUES(?) WHERE id=? ",(task_update.title,id))
        conn.commit()
        task["title"] = task_update.title
    if task_update.done is not None:
        task["done"] = task_update.done
        
    return task


@app.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    # 1. Find the task
    task = next((t for t in tasks if t["id"] == id), None)
    conn=get_db_connection()
    task=conn.execute("SELECT * FROM tasks WHERE id =?",(id,)).fetchone()
    if task is None:
        conn.close()
        return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
    cursor=conn.execute("DELETE FROM tasks WHERE id=?",(id,))
    conn.commit()
    conn.close()
    
    # 3. Return 204 No Content (FastAPI's Response object with no body)
    return Response(status_code=204)
