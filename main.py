#hello world 
from fastapi import FastAPI


app=FastAPI()

@app.get("/")
def hello():
    return {"user":"hello world"}

