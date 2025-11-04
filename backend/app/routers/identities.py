from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/identities", tags=["Identities"])

# Modèle pour l'API
class Identity(BaseModel):
    id: int
    name: str
    email: str

# "Base de données" temporaire
db: List[Identity] = []

# CREATE
@router.post("/", response_model=Identity)
def create_identity(identity: Identity):
    db.append(identity)
    return identity

# READ ALL
@router.get("/", response_model=List[Identity])
def get_identities():
    return db

# READ ONE
@router.get("/{identity_id}", response_model=Identity)
def get_identity(identity_id: int):
    for identity in db:
        if identity.id == identity_id:
            return identity
    raise HTTPException(status_code=404, detail="Identity not found")

# UPDATE
@router.put("/{identity_id}", response_model=Identity)
def update_identity(identity_id: int, updated_identity: Identity):
    for i, identity in enumerate(db):
        if identity.id == identity_id:
            db[i] = updated_identity
            return updated_identity
    raise HTTPException(status_code=404, detail="Identity not found")

# DELETE
@router.delete("/{identity_id}")
def delete_identity(identity_id: int):
    for i, identity in enumerate(db):
        if identity.id == identity_id:
            db.pop(i)
            return {"detail": "Identity deleted"}
    raise HTTPException(status_code=404, detail="Identity not found")
