from fastapi import Request
from exceptions.customExceptions import NotFoundException
from fastapi.responses import JSONResponse


async def not_found_exception_handler(request:Request,exc:NotFoundException):
    return JSONResponse(status_code=404,content={"detail":exc.message})