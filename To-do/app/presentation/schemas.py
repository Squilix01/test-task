from pydantic import BaseModel

class RequestTaskModel(BaseModel):
    name: str
    description: str

class ResponseTaskModel(BaseModel):
    id: int
    name: str
    description: str

