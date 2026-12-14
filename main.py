from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse

app = FastAPI(title="Task API")

tasks = [
    {"id": 1, "title": "Buy milk", "done": False},
    {"id": 2, "title": "Learn FastAPI", "done": False},
    {"id": 3, "title": "Push to GitHub", "done": True},
]
next_id = 4


def find_task(task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None


def not_found(task_id):
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})


@app.get("/")
def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        return not_found(task_id)
    return task


@app.post("/tasks", status_code=201)
async def create_task(request: Request):
    global next_id
    try:
        data = await request.json()
    except Exception:
        data = None
    title = data.get("title") if isinstance(data, dict) else None
    if not isinstance(title, str) or not title.strip():
        return JSONResponse(status_code=400, content={"error": "title is required"})
    task = {"id": next_id, "title": title.strip(), "done": False}
    next_id += 1
    tasks.append(task)
    return task


@app.put("/tasks/{task_id}")
async def update_task(task_id: int, request: Request):
    task = find_task(task_id)
    if task is None:
        return not_found(task_id)
    try:
        data = await request.json()
    except Exception:
        data = None
    if not isinstance(data, dict) or not ("title" in data or "done" in data):
        return JSONResponse(status_code=400, content={"error": "send a title and/or done"})
    if "title" in data:
        if not isinstance(data["title"], str) or not data["title"].strip():
            return JSONResponse(status_code=400, content={"error": "title must be non-empty text"})
        task["title"] = data["title"].strip()
    if "done" in data:
        if not isinstance(data["done"], bool):
            return JSONResponse(status_code=400, content={"error": "done must be true or false"})
        task["done"] = data["done"]
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    task = find_task(task_id)
    if task is None:
        return not_found(task_id)
    tasks.remove(task)
    return Response(status_code=204)
