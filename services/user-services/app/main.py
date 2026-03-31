from fastapi import FastAPI
from exceptions.customExceptions import NotFoundException
from exceptions.handlers import not_found_exception_handler
from contextlib import asynccontextmanager
from db.session import Base,engine
from api.routes.user_routes import router as user_router


@asynccontextmanager
async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(user_router)
app.add_exception_handler(NotFoundException,not_found_exception_handler)
@app.get("/")
def greet():
    return{"hello"}