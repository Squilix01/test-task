import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# тест на создание чистой бд и подставка её под наши эндпоинты
def test_read_empty_tasks(clear_db):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []

#тест для создания таски
def test_create_task(clear_db):
    payload = {"name": "Test Task", "description": "Test Desc"}
    response = client.post("/tasks", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Task"
    assert "id" in data  
    assert isinstance(data["id"], int)


#тест для апдейта таски
def test_update_task(clear_db):\
    #создаём
    create_resp = client.post("/tasks", json={"name": "Old Name", "description": "Old"})
    task_id = create_resp.json()["id"]
    #ну и обновляем 
    update_payload = {"name": "New Name", "description": "New"}
    response = client.put(f"/tasks/{task_id}", json=update_payload)
    
    assert response.status_code == 200
    assert response.json()["name"] == "New Name"


# тест на делит
def test_delete_task(clear_db):
    create_resp = client.post("/tasks", json={"name": "To Delete", "description": "..."})
    task_id = create_resp.json()["id"]
    
    del_resp = client.delete(f"/tasks/{task_id}")
    assert del_resp.status_code == 204

    list_resp = client.get("/tasks")
    assert list_resp.json() == []

