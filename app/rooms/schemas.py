from pydantic import BaseModel, Field
from uuid import UUID
from decimal import Decimal


class SRooms(BaseModel):
    room_id: UUID
    hotel_id: int
    name: str
    price: Decimal = Field(examples=[0.00])
    quantity: int
    facilities: list[str]


class SRoomsAdd(BaseModel):
    name: str
    price: Decimal = Field(examples=[0.00])
    quantity: int
    facilities: list[str]


class SRoomsUpdate(BaseModel):
    name: str | None = None
    price: Decimal | None = Field(default=None, examples=[0.00])
    quantity: int | None = None
    facilities: list[str] | None = None