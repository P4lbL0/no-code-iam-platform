from fastapi import APIRouter
from app.models import Identity, Workflow
from app.schemas import IdentityCreate, WorkflowCreate
from app.services import get_identities, create_identity, get_workflows, create_workflow

router = APIRouter()

# --- Identity endpoints ---
@router.get("/identities")
def read_identities():
    return get_identities()

@router.post("/identities")
def add_identity(identity: IdentityCreate):
    new_id = len(get_identities()) + 1
    identity_obj = Identity(id=new_id, **identity.dict())
    return create_identity(identity_obj)

# --- Workflow endpoints ---
@router.get("/workflows")
def read_workflows():
    return get_workflows()

@router.post("/workflows")
def add_workflow(workflow: WorkflowCreate):
    new_id = len(get_workflows()) + 1
    workflow_obj = Workflow(id=new_id, **workflow.dict())
    return create_workflow(workflow_obj)