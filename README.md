# Task API

A simple CRUD REST API for managing tasks, built with Python and FastAPI.

## Overview
- Create, read, update and delete tasks
- Tasks are stored in memory (they reset when the server restarts)
- Automatic interactive docs at /docs

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /tasks | Create a task |
| GET | /tasks | List all tasks |
| GET | /tasks/{task_id} | Get one task |
| PUT | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Task format
{"title": "Buy milk", "done": false}

## How to run
1. pip install -r requirements.txt
2. uvicorn main:app --reload
3. Open /docs in the browser to test

## Files
- main.py: the API code
- requirements.txt: dependencies (fastapi, uvicorn)

## Author
Keamogetse Matsi
