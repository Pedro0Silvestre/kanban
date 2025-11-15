from schemas.user import UserCreate, UserRead
from fastapi import APIRouter, Depends, HTTPException
from crud.users import get_user_by_email, create_user, get_user_by_id
from core.database import SessionLocal

#invetar no banco a cada requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
