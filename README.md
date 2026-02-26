# Fake Task API (In-Memory)

A simple FastAPI project to manage a To-Do list using in-memory storage.

## How to Run
1. Install dependencies: `pip install fastapi uvicorn`
2. Run the server: `uvicorn main:app --reload`
3. Open `http://127.0.0.1:8000/docs` to see the Interactive API docs.

## Features
- Full CRUD (Create, Read, Update, Delete)
- Data validation via Pydantic
- Auto-incrementing IDs
