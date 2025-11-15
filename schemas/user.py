from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    username: str
    email: EmailStr
    
    model_config = {
        "from_attributes": True
    }

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int