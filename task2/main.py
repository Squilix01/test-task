from fastapi import FastAPI
from tasks import fetch_users_task

app = FastAPI()

@app.post("/task")
def start_sync():
    task = fetch_users_task.delay()
    return {
        "message": "Задача начата", "id": task.id
    }