from typing import Annotated
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, ConfigDict, model_validator

from app.booking.schemas import SBooking
from app.users.models import Role


StrongPassword = Annotated[
                    str , Field(
                    min_length=8,
                    max_length=72,
                    description='A password of between 8 and 72 characters'
                    )
]


OptionalPassword = Annotated[
                    str | None, Field(
                    min_length=8,
                    max_length=72,
                    description="New password (fill this in if you want to change your"
                                " current one)"
                    )
]


class SUserAuth(BaseModel):
    email: Annotated[EmailStr, Field(description="User's email address")]
    password: StrongPassword


class SUserRead(BaseModel):
    id: UUID
    email: EmailStr
    is_active: Annotated[bool, Field(description="Is the account active? "
                                        "(False if blocked, or True if unblocked)")]
    role: Annotated[Role, Field(description="User access roles")]

    model_config = ConfigDict(from_attributes=True)


class SUserUpdate(BaseModel):
    email: Annotated[EmailStr | None, Field(description='New email')] = None
    old_password: OptionalPassword = None
    password: OptionalPassword = None

    @model_validator(mode='after')
    def check_password_update_logic(self) -> 'SUserUpdate':

        if self.password is not None and self.old_password is None:
            raise ValueError(
                "To set a new password, you must enter your old password")

        if self.old_password is not None and self.password is None:
            raise ValueError("You entered your old password but did not provide a new one")

        return self


class SUserWithBookings(SUserRead):
    bookings: Annotated[list[SBooking], Field(default_factory=list,
                                     description="List of all the user's reservations"
                                     )]
