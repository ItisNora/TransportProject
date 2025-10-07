from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import *
from routers.auth import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print('Server is started')
    init_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(auth_router)