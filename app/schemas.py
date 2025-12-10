from pydantic import BaseModel, EmailStr
from typing import Optional

class LoginIn(BaseModel):
  email: EmailStr
  password: str

class TokenOut(BaseModel):
  access_token: str
  refresh_token: str
  token_type: str = "bearer"

class RefreshIn(BaseModel):
  refresh_token: str

class UserCreate(BaseModel):
  email: EmailStr
  password: str
  role: str = "user"

class UserOut(BaseModel):
  id: int
  email: EmailStr
  role: str
  created_at: Optional[str] = None
