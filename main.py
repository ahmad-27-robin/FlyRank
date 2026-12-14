#hello world 
from fastapi import FastAPI

title="my First app"
version="1.0.0"
app=FastAPI(title="my First app",version=version, description="building endpoints for flyrank" )

@app.get("/")
def hello():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }


@app.get("/health")
def health():
    return {"status":"ok"}


