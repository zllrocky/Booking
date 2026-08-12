from typing import Annotated

from pydantic import BaseModel, Field
from uuid import UUID
from decimal import Decimal


class SRooms(BaseModel):
    room_id: UUID
    hotel_id: int
    name: Annotated[str, Field(min_length=1, max_length=50, description='Room name')]
    price: Annotated[Decimal, Field(ge=0, le=10000000, examples=[0.00], description='Room price for night')]
    quantity: Annotated[int, Field(ge=0, le=10000, description='Number of available rooms')]
    facilities: Annotated[list[str], Field(default_factory=list,
                                  description="Description of what's included in the room")]


class SRoomsAdd(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=50, description='Add room name')]
    price: Annotated[Decimal, Field(ge=0, le=10000000, examples=[0.00], description='Add room price for night')]
    quantity: Annotated[int, Field(ge=0, le=10000, description='Add number of available rooms')]
    facilities: Annotated[list[str], Field(max_length=50, default_factory=list,
                                  description="Add a description of what is included in the room rate")]


class SRoomsUpdate(BaseModel):
    name: Annotated[str | None, Field(min_length=1, max_length=50, description='Add room name')] = None
    price: Annotated[Decimal | None, Field(ge=0, le=10000000, examples=[0.00], description='Room price')] = None
    quantity: Annotated[int | None, Field(ge=0, le=10000, description='Number of available rooms')] = None
    facilities: Annotated[list[str] | None, Field(max_length=50, description="Description of what's included in the room" )] = None