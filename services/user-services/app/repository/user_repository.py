from sqlalchemy.ext.asyncio import AsyncSession
from schemas.user_schema import UserCreate,UserUpdate
from models.user_models import User
from sqlalchemy import select

class UserRepository():
    
    @staticmethod
    async def create(db:AsyncSession,user:UserCreate):
        new_user = User(**user.model_dump())
        
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        
        return new_user
    
    
    @staticmethod
    async def get(db:AsyncSession):
        users= await db.execute(select(User))
        return users.scalars().all()
    
    @staticmethod
    async def get_by_id(db:AsyncSession,user_id:int):
        user = await db.execute(select(User).where(User.id == user_id))
        return user.scalar_one_or_none()
    
    @staticmethod
    async def update(db:AsyncSession,db_user:User,user_update:UserUpdate):
        update_user = user_update.model_dump(exclude_unset=True)
        
        for key,value in update_user.items():
            setattr(db_user,key,value)
            
        await db.commit()
        await db.refresh(db_user)
        return  db_user
            
    
    @staticmethod
    async def delete(db:AsyncSession,user:User):
        await db.delete(user)
        await db.commit()
        return  
        