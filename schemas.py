from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
from datetime import date
import uuid
import re

# Gym description
class Gym_Membership(BaseModel):
    name: str
    email:EmailStr
    address: str
    post_code: str
    city: str
    date_birth: date
    password: str

    class Config:
        from_attributes = True

# Password condition
    @validator('password')
    def validator_password(cls,value):
        if len(value)< 10:
            raise ValueError('Password must be at least 10 characters long. ')
        if not re.search(r'\d',value):
            raise ValueError('Password must contain at least one digit. ')
        return value

# Create id for users 
class User_ID(Gym_Membership):
    user_id: str = Field(default_factory= lambda:str(uuid.uuid4()))
