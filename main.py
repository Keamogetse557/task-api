from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task API")

class TaskIn(BaseModel):
    title: str
        done: bool = False

        tasks = {}
        next_id = 1

        @app.post("/tasks", status_code=201)
        def create_task(task: TaskIn):
            global next_id
                new = {"id": next_id, **task.model_dump()}
                    tasks[next_id] = new
                        next_id += 1
                            return new

                            @app.get("/tasks")
                            def list_tasks():
                                return list(tasks.values())

                                @app.get("/tasks/{task_id}")
                                def get_task(task_id: int):
                                    if task_id not in tasks:
                                            raise HTTPException(status_code=404, detail="Task not found")
                                                return tasks[task_id]

                                                @app.put("/tasks/{task_id}")
                                                def update_task(task_id: int, task: TaskIn):
                                                    if task_id not in tasks:
                                                            raise HTTPException(status_code=404, detail="Task not found")
                                                                tasks[task_id] = {"id": task_id, **task.model_dump()}
                                                                    return tasks[task_id]

                                                                    @app.delete("/tasks/{task_id}")
                                                                    def delete_task(task_id: int):
                                                                        if task_id not in tasks:
                                                                                raise HTTPException(status_code=404, detail="Task not found")
                                                                                    del tasks[task_id]
                                                                                        return {"message": "Task deleted"}/docs