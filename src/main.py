from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.core.database import create_db_and_tables
from src.api import router
from src.api.exceptions import setup_exceptions


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="mcp-agent", version="0.1.0", lifespan=lifespan)

setup_exceptions(app)
app.include_router(router)
