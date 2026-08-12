from typing import Annotated
from uuid import UUID
from pydantic import BaseModel, Field

from app.users.schemas import SUserRead


class SHotel(BaseModel):
    hotel_id: int
    owner_id: UUID
    name: Annotated[str, Field(min_length=1, max_length=50, description='Hotel name')]
    location: Annotated[str, Field(min_length=1, max_length=50, description='Hotel location')]
    latitude: Annotated[float, Field(ge=-90.0, le=90.0, description='Latitude')]
    longitude: Annotated[float, Field(ge=-180.0, le=180.0, description='Longitude')]
    rooms_quantity: Annotated[int, Field(ge=0, le=10000, description='Number of available rooms in hotel')]
    image_id: Annotated[int, Field(description="ID of the hotel's main photo (foreign key to the images table)")]
    services: Annotated[list[str], Field(default_factory=list, description='Services included')]


class SHotelAdd(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=50, description='Add hotel name')]
    location: Annotated[str, Field(min_length=1, max_length=50, description='Add hotel location')]
    latitude: Annotated[float, Field(ge=-90.0, le=90.0, description='Latitude')]
    longitude: Annotated[float, Field(ge=-180.0, le=180.0, description='Longitude')]
    rooms_quantity: Annotated[int, Field(ge=0, le=10000, description='Add number of available rooms in hotel')]
    image_id: Annotated[int, Field(description="ID of the hotel's main photo (foreign key to the images table)")]
    services: Annotated[list[str], Field(max_length=50, default_factory=list, description='Add services included')]


class SHotelUpdate(BaseModel):
    name: Annotated[str | None, Field(min_length=1, max_length=50,
                             description='Hotel name')] = None
    location: Annotated[str | None, Field(min_length=1, max_length=50,
                                 description='Hotel location')] = None
    latitude: Annotated[float | None, Field(ge=-90.0, le=90.0, description='Latitude')] = None
    longitude: Annotated[float | None, Field(ge=-180.0, le=180.0, description='Longitude')] = None
    rooms_quantity: Annotated[int | None, Field(ge=0, le=10000,
                                       description='Number of available rooms in hotel')] = None
    image_id: Annotated[int | None, Field(description="ID of the hotel's main photo (foreign key to the images table)")] = None
    services: Annotated[list[str] | None, Field(max_length=50, description='Services included')] = None


class SHotelWithOwner(SHotel):
    owner: SUserRead