from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

# --- Modèle Pydantic (structure du workflow)
class Workflow(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    active: bool = True

# --- Simulation de base de données en mémoire
workflows_db = []

# --- CRUD Workflows
@router.get("/workflows", response_model=List[Workflow])
def get_workflows():
    return workflows_db

@router.get("/workflows/{workflow_id}", response_model=Workflow)
def get_workflow(workflow_id: int):
    for w in workflows_db:
        if w.id == workflow_id:
            return w
    raise HTTPException(status_code=404, detail="Workflow not found")

@router.post("/workflows", response_model=Workflow)
def create_workflow(workflow: Workflow):
    workflows_db.append(workflow)
    return workflow

@router.put("/workflows/{workflow_id}", response_model=Workflow)
def update_workflow(workflow_id: int, updated_workflow: Workflow):
    for i, w in enumerate(workflows_db):
        if w.id == workflow_id:
            workflows_db[i] = updated_workflow
            return updated_workflow
    raise HTTPException(status_code=404, detail="Workflow not found")

@router.delete("/workflows/{workflow_id}")
def delete_workflow(workflow_id: int):
    for i, w in enumerate(workflows_db):
        if w.id == workflow_id:
            workflows_db.pop(i)
            return {"detail": "Workflow deleted"}
    raise HTTPException(status_code=404, detail="Workflow not found")
