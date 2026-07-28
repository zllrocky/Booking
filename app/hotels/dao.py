from sqlalchemy import select

from app.dao.base import BaseDAO
from app.database import async_session_maker
from app.hotels.models import Hotels
from app.users.models import Users


class HotelsDAO(BaseDAO):
    model = Hotels

    @classmethod
    async def find_all_with_owners(cls, limit: int = 50, offset: int = 0):
        query = select(cls.model, Users).join(Users, cls.model.owner_id == Users.id)
        query = query.limit(limit).offset(offset)
        async with async_session_maker() as session:
            result = await session.execute(query)
            hotels = []
            for hotel, user in result.all():
                hotel_dict = hotel.__dict__.copy()
                hotel_dict["owner"] = user
                hotels.append(hotel_dict)
            return hotels