from pydantic import BaseModel
from typing import Optional

class Identity(BaseModel):
    id: int
    name: str
    email: str

class Workflow(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
