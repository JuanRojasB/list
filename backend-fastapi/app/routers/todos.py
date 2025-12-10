from fastapi import APIRouter, HTTPException
from ..schemas.todo import TodoCreate, TodoUpdate, TodoOut
from ..db import get_model

router = APIRouter()

@router.get("/", response_model=list[TodoOut])
async def list_todos():
    model = get_model()
    return await model.list()

@router.post("/", response_model=TodoOut, status_code=201)
async def create_todo(payload: TodoCreate):
    if not payload.title.strip():
        raise HTTPException(status_code=400, detail="El título es obligatorio")
    model = get_model()
    return await model.create({"title": payload.title.strip(), "description": payload.description or "", "status": "pending"})

@router.put("/{id}", response_model=TodoOut)
async def update_todo(id: str, payload: TodoUpdate):
    model = get_model()
    updated = await model.update(id, payload.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail="No encontrado")
    return updated

@router.delete("/{id}")
async def delete_todo(id: str):
    model = get_model()
    ok = await model.delete(id)
    if not ok:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"ok": True}
