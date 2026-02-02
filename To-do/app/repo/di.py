from app.repo.repository import TaskRepository
from app.database.model_mock import mock_model

async def get_model():
    return TaskRepository(mock_model)
