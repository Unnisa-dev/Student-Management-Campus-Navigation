from fastapi import APIRouter, Depends, HTTPException, Security
from pydantic import BaseModel
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os

load_dotenv()

from fastapi.security import APIKeyHeader

from app.database import users_collection
    

import uuid

router = APIRouter(prefix="/api", tags=["Authentication"])

SECRET_KEY = os.getenv("SECRET_KEY")

ALGORITHM =  os.getenv("ALGORITHM")

ACCESS_TOKEN_EXPIRE_MINUTES = 60

api_key_header = APIKeyHeader(name="session-id")

class LoginRequest(BaseModel):
    username: str
    password: str

def verify_session(token: str = Security(api_key_header)):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return username

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
    minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update(
        {"exp": expire}
    )

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


@router.post("/login")
def login(user: LoginRequest):

    db_user = users_collection.find_one(
    {"username": user.username}
)

    if db_user and db_user["password"] == user.password:

        token = create_access_token({"sub": user.username})

        return {
        "access_token": token,
        "token_type": "bearer"
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid username or password"
    )

