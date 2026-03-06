from fastapi import FastAPI
from database import engine, Base
import models
from routers import projects, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project Manager API")

app.include_router(projects.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    return {"message": "API is running"}