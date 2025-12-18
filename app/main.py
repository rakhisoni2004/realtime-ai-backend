from fastapi import FastAPI
from app.websocket import router as websocket_router

app = FastAPI()

app.include_router(websocket_router)

@app.get("/")
def root():
    return {"status": "ok"}
