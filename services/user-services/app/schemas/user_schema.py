from pydantic import BaseModel
from typing import Optional,List


class UserBase(BaseModel):
    name:str
    age:int
    
    
class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name:str=Optional[None]
    age:int=Optional[None]
    
class UserResponse(UserBase):
    id:int
    
    
    class Config:
        from_attributes = True
        
