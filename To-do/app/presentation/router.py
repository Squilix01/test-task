from fastapi import APIRouter, Depends, HTTPException, status

from app.repo.di import get_model
from app.presentation.schemas import ResponseTaskModel, RequestTaskModel
from app.repo.repository import TaskRepository


router = APIRouter()


@router.get("/tasks", response_model=list[ResponseTaskModel])
async def get_task(mock_db = Depends(get_model)):
    task_data = await mock_db.get_tasks()
    return task_data


@router.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(task: RequestTaskModel, mock_db: TaskRepository = Depends(get_model)):
    task_data = task.model_dump()
    new_task = await mock_db.add_task(task_data)
    return new_task


@router.put("/tasks/{id}", response_model=ResponseTaskModel)
async def update_task(id: int, task: RequestTaskModel, mock_db: TaskRepository = Depends(get_model)):
    task_data = task.model_dump()
    updated_task = await mock_db.update_task(id, task_data)
    if updated_task is None:
        raise HTTPException(status_code=404, detail="Задача не знайдена")
    return updated_task

@router.delete("/tasks/{id}", status_code=204)
async def delete_task(id: int, mock_db: TaskRepository = Depends(get_model)):
    await mock_db.delete_task(id)
    return status.HTTP_204_NO_CONTENT