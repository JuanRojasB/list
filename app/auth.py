import os
import datetime
import jwt
from passlib.hash import pbkdf2_sha256 as pass_hash
from dotenv import load_dotenv

load_dotenv()
ALGO = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_MIN = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
REFRESH_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))
SECRET = os.getenv("SECRET_KEY")
REFRESH_SECRET = os.getenv("REFRESH_SECRET_KEY")

if not SECRET or not REFRESH_SECRET:
    raise RuntimeError("SECRET_KEY and REFRESH_SECRET_KEY are required")

def hash_password(p: str) -> str:
    return pass_hash.hash(p)

def verify_password(p: str, h: str) -> bool:
    return pass_hash.verify(p, h)

def create_access_token(sub: str) -> str:
    exp = datetime.datetime.utcnow() + datetime.timedelta(minutes=ACCESS_MIN)
    return jwt.encode({"sub": sub, "exp": exp}, SECRET, algorithm=ALGO)

def create_refresh_token(sub: str) -> str:
    exp = datetime.datetime.utcnow() + datetime.timedelta(days=REFRESH_DAYS)
    return jwt.encode({"sub": sub, "exp": exp}, REFRESH_SECRET, algorithm=ALGO)

def decode_access(token: str) -> dict:
    return jwt.decode(token, SECRET, algorithms=[ALGO])

def decode_refresh(token: str) -> dict:
    return jwt.decode(token, REFRESH_SECRET, algorithms=[ALGO])
