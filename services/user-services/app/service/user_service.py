from sqlalchemy.ext.asyncio import AsyncSession
from repository.user_repository import UserRepository
from schemas.user_schema import UserCreate,UserUpdate
from exceptions.customExceptions import NotFoundException


class UserServices():
    
    
    @staticmethod
    async def create_user(db:AsyncSession,user_data:UserCreate):
        users = await UserRepository.create(db,user_data)
        return users
    
    @staticmethod
    async def get_users(db:AsyncSession):
        users = await UserRepository.get(db)
        return users
        
        
    @staticmethod
    async def get_users_by_id(db:AsyncSession,user_id:int):
        user = await UserRepository.get_by_id(db,user_id)
        return user
    
    @staticmethod
    async def update_user(db:AsyncSession,user_id:int,user:UserUpdate):
        db_user = await UserRepository.get_by_id(db,user_id)
        if not db_user:
            raise NotFoundException(f"User with id {user_id} not found")
        
        update_user = await UserRepository.update(db,db_user,user)
        return update_user
    
    @staticmethod
    async def delete_user(db:AsyncSession,user_id:int):
        user = await UserRepository.get_by_id(db,user_id)
        
        if not user:
            raise NotFoundException(f"User with id{user_id} not found")
        
        delete_user = await UserRepository.delete(db,user)
        return {"message":"User deleted"}