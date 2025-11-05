from fastapi import FastAPI
from app.routers import user_router
from app.routers import identities
from app.routers import workflows

app = FastAPI(title="No-Code IAM Platform")

app.include_router(user_router.router)
app.include_router(identities.router)
app.include_router(workflows.router)

@app.get("/")
def root():
    return {"message": "API IAM est en ligne 🚀"}
