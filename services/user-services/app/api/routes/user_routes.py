from fastapi import APIRouter,Depends
from service.user_service import UserServices
from schemas.user_schema import UserCreate,UserResponse,UserUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from api.deps import get_db 
from typing import List
from core.security import verify_token


# router = APIRouter(prefix="/api/users",tags=["USERS"],dependencies=[Depends(verify_token)])
router = APIRouter(prefix="/api/users",tags=["USERS"])

@router.post("/",response_model=UserResponse)
async def create_user(user_create:UserCreate,db:AsyncSession=Depends(get_db)):
    return await UserServices.create_user(db,user_create)

@router.get("/",response_model=List[UserResponse])
async def get_all_users(db:AsyncSession=Depends(get_db)):
    return await UserServices.get_users(db)

@router.get("/{user_id}",response_model=UserResponse)
async def get_user_by_id(user_id:int,db:AsyncSession=Depends(get_db)):
    return await UserServices.get_users_by_id(db,user_id)


@router.patch("/{user_id}",response_model=UserResponse)
async def update_user(user_id:int,useru:UserUpdate,db:AsyncSession=Depends(get_db)):
    return await UserServices.update_user(db,user_id,useru)

@router.delete("/{user_id}")
async def delete_user(user_id:int,db:AsyncSession=Depends(get_db)):
    return await UserServices.delete_user(db,user_id)
    