from fastapi import FastAPI
from src.routers.user import router

app = FastAPI(title="DevOps Lab 5")
app.include_router(router)

@app.get("/")
def root():
    return {"status": "ok"}
