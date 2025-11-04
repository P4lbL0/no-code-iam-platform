from app.models import Identity, Workflow

identities = []
workflows = []

def get_identities():
    return identities

def create_identity(identity: Identity):
    identities.append(identity)
    return identity

def get_workflows():
    return workflows

def create_workflow(workflow: Workflow):
    workflows.append(workflow)
    return workflow