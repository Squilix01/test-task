import pytest
from app.repo.di import get_model
from app.repo.repository import TaskRepository
from app.main import app

@pytest.fixture
def clear_db():
    test_db = []
    test_repo = TaskRepository(test_db)
    
    def get_test_repo():
        return test_repo
    
    app.dependency_overrides[get_model] = get_test_repo
    yield test_repo
    app.dependency_overrides = {}