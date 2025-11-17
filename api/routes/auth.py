from fastapi import APIRouter, Depends,HTTPException
from pydantic import BaseModel
from models.user import User
from core.security import verify_password,create_access_token
from core.database import SessionLocal
from sqlalchemy.orm import Session
from crud.users import get_user_by_email

#invetar no banco a cada requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class LoginSchema(BaseModel):
    email: str
    password: str



router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login")
def login(credential: LoginSchema, db: Session =Depends(get_db)) -> str:
    #buscar no db o usuario vinculado ao email 
    user = get_user_by_email(db,credential.email)
    if user == None:
        raise HTTPException(status_code=404, detail='Email not registred')
         
    #se email estiver cadastrado verificar a senha
    if verify_password(credential.password,user.hashed_password):
        
        #se senha estiver correta gera o jwt e login
        payload = {'sub': user.id}
        
        return create_access_token(payload)
    
    # se a senha for falsa solta mensagem de senha incorreta
    raise HTTPException(status_code=400,detail='wrong password')
        
            