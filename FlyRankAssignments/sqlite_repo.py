
import sqlite3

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
