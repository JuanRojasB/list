from fastapi import APIRouter, HTTPException
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models import Todo

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[dict])
def list_todos(db: Session = Depends(get_db)):
    items = db.query(Todo).order_by(Todo.id.desc()).all()
    return [
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "status": t.status,
            "created_at": t.created_at.isoformat() if t.created_at else None,
        }
        for t in items
    ]

@router.post("/", response_model=dict)
def create_todo(payload: dict, db: Session = Depends(get_db)):
    title = (payload.get("title") or "").strip()
    if not title:
        raise HTTPException(status_code=400, detail="Title is required")
    todo = Todo(
        title=title,
        description=payload.get("description"),
        status=(payload.get("status") or "pending"),
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "id": todo.id,
        "title": todo.title,
        "description": todo.description,
        "status": todo.status,
        "created_at": todo.created_at.isoformat() if todo.created_at else None,
    }

@router.put("/{todo_id}", response_model=dict)
def update_todo(todo_id: int, payload: dict, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    if "title" in payload:
        title = (payload.get("title") or "").strip()
        if not title:
            raise HTTPException(status_code=400, detail="Title is required")
        todo.title = title
    if "description" in payload:
        todo.description = payload.get("description")
    if "status" in payload:
        status = payload.get("status")
        if status not in ("pending", "completed"):
            raise HTTPException(status_code=400, detail="Invalid status")
        todo.status = status
    db.commit()
    db.refresh(todo)
    return {
        "id": todo.id,
        "title": todo.title,
        "description": todo.description,
        "status": todo.status,
        "created_at": todo.created_at.isoformat() if todo.created_at else None,
    }

@router.delete("/{todo_id}", response_model=dict)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"ok": True, "id": todo_id}
