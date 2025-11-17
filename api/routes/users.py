from schemas.user import UserCreate, UserRead
from sqlalchemy import Session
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

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register", response_model=UserRead)
def register_user(user: UserCreate, db:Session=Depends(get_db)) -> UserRead:
    db_user = create_user(db, user)
    return db_user

@router.get("/{id}", response_model=UserRead)
def get_user_id(id :int, db:Session=Depends(get_db)) -> UserRead:
    user = get_user_by_id(db,id)
    if user:
        return user
    raise HTTPException(status_code=404, detail="User not found")


        
