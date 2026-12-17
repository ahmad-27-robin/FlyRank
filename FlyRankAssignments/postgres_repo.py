
from database import get_db_connection

def convert_to_bool(tasks, not_list=False):
    if tasks is None:
        return None
    if  not_list:
        tasks["done"]=bool(tasks["done"])
        return tasks
    for t in tasks:
        t["done"]= bool(t["done"])
    
    return tasks

def get_all_tasks():
    conn= get_db_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    tasks=cursor.fetchall()
    conn.close()
    return convert_to_bool(tasks)

def get_task_by_id(id:int):
    conn=get_db_connection()
    cursor=conn.cursor()
    task=cursor.execute("SELECT * FROM tasks WHERE id=(%s)",(id,)).fetchone()
    conn.close()
    return convert_to_bool(tasks=task , not_list=True)


def create_task(title :str):
    conn=get_db_connection()
    cursor=conn.cursor()
    cursor.execute("INSERT INTO tasks (title , done) VALUES (%s,%s) RETURNING id , title,done",(title, False))
    new_Task=cursor.fetchone()
    conn.commit()
    conn.close()
    return convert_to_bool(new_Task, not_list=True)



def updated_task_func(id:int , title:str=None ,done:bool=None ):
    conn= get_db_connection()
    cursor=conn.cursor()
    cursor.execute("UPDATE tasks SET title=%s , done=%s WHERE id = %s",(title, done ,id))
    conn.commit()
    updated_task= cursor.execute("SELECT * FROM tasks WHERE id=%s",(id,)).fetchone()
    conn.close()
    return convert_to_bool(updated_task)


def deleted_task(id:int):
    conn=get_db_connection()
    cursor=conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id=%s",(id,))
    conn.commit()
    conn.close()




    



