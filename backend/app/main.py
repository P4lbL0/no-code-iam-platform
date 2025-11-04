from fastapi import FastAPI
from app.routers import users

app = FastAPI(title="No-Code IAM Platform")

app.include_router(users.router)

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur la plateforme No-Code IAM"}
