# 🚀 Flyrank Task API

A RESTful CRUD API for managing tasks, built with **FastAPI** and **Python**.
This project was built stage-by-stage as part of a backend internship curriculum —
from a "hello world" server all the way to a complete Create / Read / Update / Delete API
with validation, proper HTTP status codes, and persistent SQLite storage.

![Flyrank Task API — Swagger UI](docs/swagger-ui.png)

> The image above is FastAPI's auto-generated interactive documentation
> (available at `/docs` when the server is running).

## 🛠 Tech Stack

| Layer      | Tool                          |
|------------|-------------------------------|
| Language   | Python 3                      |
| Framework  | FastAPI                       |
| Validation | Pydantic                      |
| Server     | Uvicorn                       |
| Database   | SQLite (via `sqlite3`)        |

## 🗄️ Database & Storage

### Why SQLite?
SQLite was chosen for this stage because it is **built directly into Python** (zero extra installations required), requires no separate database server to run, and is perfect for prototyping. It allows the app to persist data across server restarts without the overhead of setting up PostgreSQL just yet.

### Where is the database stored?
The database is stored as a single file named **`tasks.db`** in the root directory of the project. 
*(Note: This file is explicitly ignored by `.gitignore` so it is never committed to version control. When a user clones the repo, the database is automatically generated on the first run).*

### Database Viewer
Below is a screenshot of the database being queried directly using **DB Browser for SQLite**:

![DB Browser for SQLite Query](docs/db-browser.png)

### Example SQL Query
Here is an example of a raw SQL query executed directly against the database to find all incomplete tasks:
```sql
SELECT * FROM tasks WHERE done = 0;