from pydantic import BaseModel, EmailStr
from typing import Optional

class SignupSchema(BaseModel):
    email: EmailStr
    password: str
    role: str = "user"

class LoginSchema(BaseModel):
    email: EmailStr
    password: str
