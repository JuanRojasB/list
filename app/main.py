import os
from fastapi import FastAPI, Depends, HTTPException, status
from typing import List
from fastapi.middleware.cors import CORSMiddleware
from app.routers.todos import router as todos_router
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from .db import Base, engine, SessionLocal
from .models import User
from .schemas import LoginIn, TokenOut, RefreshIn, UserCreate, UserOut
from .auth import create_access_token, create_refresh_token, decode_access, decode_refresh, hash_password, verify_password

app = FastAPI(title="FastAPI SQLAlchemy JWT")

origins = ["*"] if os.getenv("ENV") != "production" else [os.getenv("FRONTEND_URL", "*")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# Mount Todos API to match frontend expectations
app.include_router(todos_router, prefix="/api/todos", tags=["todos"])

# Ensure tables exist for first run (Alembic can manage later)
Base.metadata.create_all(bind=engine)

security = HTTPBearer()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(cred: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    try:
        payload = decode_access(cred.credentials)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    email = payload.get("sub")
    user = db.query(User).filter_by(email=email).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/auth/login", response_model=TokenOut)
def login(payload: LoginIn, db: Session = Depends(get_db)):
    u = db.query(User).filter_by(email=payload.email).first()
    if not u or not verify_password(payload.password, u.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": create_access_token(u.email), "refresh_token": create_refresh_token(u.email)}

@app.post("/auth/refresh", response_model=TokenOut)
def refresh(payload: RefreshIn, db: Session = Depends(get_db)):
    try:
        data = decode_refresh(payload.refresh_token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    email = data.get("sub")
    u = db.query(User).filter_by(email=email).first()
    if not u:
        raise HTTPException(status_code=401, detail="User not found")
    return {"access_token": create_access_token(email), "refresh_token": create_refresh_token(email)}

@app.get("/users", response_model=List[UserOut])
def list_users(current=Depends(get_current_user), db: Session = Depends(get_db)):
    return [
        UserOut(id=u.id, email=u.email, role=u.role, created_at=u.created_at.isoformat() if u.created_at else None)
        for u in db.query(User).order_by(User.id.desc()).all()
    ]

@app.post("/users", response_model=UserOut, status_code=201)
def create_user(payload: UserCreate, current=Depends(get_current_user), db: Session = Depends(get_db)):
    if db.query(User).filter_by(email=payload.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")
    u = User(email=payload.email, password_hash=hash_password(payload.password), role=payload.role)
    db.add(u)
    db.commit()
    db.refresh(u)
    return UserOut(id=u.id, email=u.email, role=u.role, created_at=u.created_at.isoformat() if u.created_at else None)
