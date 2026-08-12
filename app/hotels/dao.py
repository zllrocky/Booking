from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.dao.base import BaseDAO
from app.database import async_session_maker
from app.hotels.models import Hotels


class HotelsDAO(BaseDAO):
    model = Hotels

    @classmethod
    async def find_all_with_owners(cls, limit: int = 50, offset: int = 0):
        query = select(cls.model).options(joinedload(cls.model.owner))
        query = query.limit(limit).offset(offset)

        async with async_session_maker() as session:
            result = await session.execute(query)
            return result.scalars().all()


