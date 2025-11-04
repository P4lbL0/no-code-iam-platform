from pydantic import BaseModel
from typing import Optional

class IdentityCreate(BaseModel):
    name: str
    email: str

class WorkflowCreate(BaseModel):
    name: str
    description: Optional[str] = None