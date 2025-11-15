from models.user import User
from sqlalchemy.orm import Session
from schemas.user import UserCreate

#recuperar usuario pelo email
def get_user_by_email(db: Session, email: str) -> User:
    
    user = db.query(User).filter(User.email == email).first()
    
    if user:
        return user
    
    return None

#buscar usuario pelo id
def get_user_by_id(db: Session, user_id: int) -> User:
    
    user = db.query(User).filter(User.id == user_id).first()
    
    if user:
        return user
    
    return None


#criar novo usuario
def create_user(db: Session, user: UserCreate) -> User:
    
    #veririficar se o usuario ja existe
    existing_user = get_user_by_email(db, user.email)
    
    if existing_user:
        raise Exception("Email already registered")
    
    #transformando o chema em um obj User
    user_obj = User(
        username=user.username,
        email=user.email,
        hashed_password=user.password  
    )
    
    #adicionando objeto no banco
    db.add(user_obj) #adiciona no banco
    db.commit() #salva
    db.refresh(user_obj) #atualiza
    return user_obj

