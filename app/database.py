from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine

from app.config import settings


sync_url = settings.DATABASE_URL.replace("asyncpg", "psycopg2")
sync_engine = create_engine(sync_url)
session_maker = sessionmaker(sync_engine, expire_on_commit=False)


engine = create_async_engine(settings.DATABASE_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass