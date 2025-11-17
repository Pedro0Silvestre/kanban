from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from jose import jwt
import os
from dotenv import load_dotenv

load_dotenv()
#salvando os dados
expires_minutes = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES'))
secret_key = os.getenv('SECRET_KEY')
algorithm = os.getenv('ALGORITHM')

#arquivo de criptografia das senhas para o cadastro e login 

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")  

#funcao de hash
def hash_password(password:str) -> str:
    
    return pwd_context.hash(password)

#verificar se a senha enviada no login é a mesma no banco
def verify_password(password:str, hashed_password:str):
    return pwd_context.verify(password,hashed_password)

def create_access_token(data: dict, expires_minutes: int | None = None) -> str:
    # copia os dados
    to_encode = data.copy()  
    # define expiração
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    #inserir no nosso payload
    to_encode['exp'] = expire
    # gera o JWT
    token = jwt.encode(to_encode,secret_key,algorithm=algorithm)
    return token

    
    

    