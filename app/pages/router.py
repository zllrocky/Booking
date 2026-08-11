from uuid import UUID

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from app.hotels.dao import HotelsDAO
from app.rooms.dao import RoomsDAO

router = APIRouter(prefix="/pages", tags=["Frontend"])
templates = Jinja2Templates(directory="templates")


@router.get("/hotels")
async def get_all_hotels_page(request: Request,
                              location: str | None = None,
                              name:str | None = None):
    if not location:
        location=None
    if not name:
        name=None
    hotels = await HotelsDAO.find_all(location=location,
                                      name=name)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"hotels": hotels}
    )


@router.get('/hotels/{hotel_id}/rooms')
async def get_all_rooms_for_id_page(request: Request,
                                    hotel_id: int):
    rooms = await RoomsDAO.find_all(hotel_id=hotel_id)

    return templates.TemplateResponse(
        request=request,
        name='rooms.html',
        context={'rooms': rooms, 'hotel_id': hotel_id}

    )


@router.get('/hotels/{hotel_id}/rooms/{room_id}')
async def get_info_for_room_id_page(request: Request,
                                    room_id: UUID):
    room = await RoomsDAO.find_one_or_none(room_id=room_id)

    return templates.TemplateResponse(
        request=request,
        name='room_detail.html',
        context={'room': room}
    )