from fastapi import FastAPI
from app.api.health import router as health_router #import the health router from the health.py file
from app.config import settings #import project settings from setting.py
from app.api.upload import router as upload_router
from app.api.query import router as query_router
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

#register the health router with the fastapi application
app.include_router(health_router)

app.include_router(upload_router)

app.include_router(query_router)

@app.get("/")
def home ():
    return {"message": f"welcome to {settings.PROJECT_NAME}"}

