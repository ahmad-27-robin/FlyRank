# Flyrank Task API

A RESTful CRUD API for managing tasks, built with **FastAPI** and **Python**.
This project was built stage-by-stage as part of a backend internship curriculum —
from a "hello world" server all the way to a complete Create / Read / Update / Delete API
with validation and proper HTTP status codes.

![Flyrank Task API — Swagger UI](docs/swagger-ui.png)

> The image above is FastAPI's auto-generated interactive documentation
> (available at `/docs` when the server is running).

##  Tech Stack

| Layer      | Tool                          |
|------------|-------------------------------|
| Language   | Python 3                      |
| Framework  | FastAPI                       |
| Validation | Pydantic                      |
| Server     | Uvicorn                       |
| Storage    | In-memory list (mock database)|

##  Features

- ✅ Full **CRUD** operations on tasks
- ✅ Request validation with **Pydantic** schemas
- ✅ Correct HTTP status codes (`201`, `200`, `204`, `400`, `404`)
- ✅ A `/health` endpoint (the professional "is the server alive?" habit)
- ✅ Auto-generated interactive docs via Swagger UI

##  Endpoints

| Method   | Path            | Description                  | Success | Errors |
|----------|-----------------|------------------------------|---------|--------|
| `GET`    | `/`             | API info / front door        | `200`   | —      |
| `GET`    | `/health`       | Health check                 | `200`   | —      |
| `GET`    | `/tasks`        | List all tasks               | `200`   | —      |
| `GET`    | `/tasks/{id}`   | Get a single task            | `200`   | `404`  |
| `POST`   | `/tasks`        | Create a new task            | `201`   | `400`  |
| `PUT`    | `/tasks/{id}`   | Update a task's title/done   | `200`   | `400`, `404` |
| `DELETE` | `/tasks/{id}`   | Remove a task                | `204`   | `404`  |

##  Getting Started

### 1. Install dependencies
```bash
pip install fastapi uvicorn
