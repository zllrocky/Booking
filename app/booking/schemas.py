from uuid import UUID
from typing import Annotated, Literal
from decimal import Decimal
from pydantic import BaseModel, Field, model_validator
from datetime import date

from app.booking.models import BookingStatus


class SBooking(BaseModel):
    booking_id: UUID
    room_id: UUID
    user_id: UUID
    date_from: Annotated[date ,Field(examples=['2026-08-11'], description='Check-in Date')]
    date_to: Annotated[date, Field(examples=['2026-08-11'], description='Departure Date')]
    price: Annotated[Decimal, Field(ge=0, le=10000000, examples=[0.00], description='Price for night')]
    total_cost: Annotated[Decimal, Field(ge=0, le=10000000, examples=[0.00], description='Total price')]
    total_days: Annotated[int, Field(gt=0, description='Total days')]
    status: Annotated[BookingStatus, Field(description='Payment status')]

class SAddBooking(BaseModel):
    room_id: UUID
    date_from: Annotated[date, Field(examples=['2026-08-11'], description='Add check-in Date')]
    date_to: Annotated[date, Field(examples=['2026-08-11'], description='Add departure Date')]

    @model_validator(mode='after')
    def check_date_from_before_date_to(self):
        if self.date_from >= self.date_to:
            raise ValueError("The check-out date (date_to) must be later than the check-in date (date_from)")
        return self


class SUpdateBooking(BaseModel):
    date_from: Annotated[date, Field(examples=['2026-08-11'], description='Check-in Date')]
    date_to: Annotated[date, Field(examples=['2026-08-11'], description='Departure Date')]

    @model_validator(mode='after')
    def check_date_from_before_date_to(self):
        if self.date_from >= self.date_to:
            raise ValueError(
                "The check-out date (date_to) must be later than the check-in date (date_from)")
        return self


class SBookingCancel(BaseModel):
    status: Annotated[Literal[BookingStatus.CANCELLED],
    Field(description='Canceling a booking and setting the status to "canceled"')
    ] = BookingStatus.CANCELLED