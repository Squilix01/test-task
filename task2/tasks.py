import os
import csv
import requests
from celery import Celery

broker_url = os.getenv("BROKER_URL")

celery_app = Celery(
    'tasks',
    broker=broker_url
)

@celery_app.task
def fetch_users_task():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()
    
    with open("users.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "email"])
        for user in users:
            writer.writerow([user["id"], user["name"], user["email"]])
            
    return f"Сохранено"