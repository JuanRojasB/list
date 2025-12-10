from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers.todos import router as todos_router
from .db import connect_db
import os

app = FastAPI(title="Todo API")

origins = [os.getenv("FRONTEND_URL", "*")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    await connect_db()

@app.get("/health")
async def health():
    return {"ok": True}

app.include_router(todos_router, prefix="/api/todos", tags=["todos"])
