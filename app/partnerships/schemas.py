from typing import Annotated

from pydantic import BaseModel, EmailStr, Field
from pydantic_extra_types.phone_numbers import PhoneNumber
from app.partnerships.models import RequestStatus
from datetime import datetime

class SPartnershipsRequestCreate(BaseModel):
    company_name: Annotated[str, Field(min_length=1, max_length=99, description='Company name')]
    tax_id: Annotated[str, Field(min_length=5, max_length=30, pattern=r"^[0-9A-Za-z]+$",
                        description='Tax ID number (numbers and Latin letters only, no spaces)')]
    contact_phone: Annotated[PhoneNumber, Field(description='Contact phone number')]
    contact_email: Annotated[EmailStr, Field(description='Contact email')]


class SPartnershipsRequestResponse(SPartnershipsRequestCreate):
    id : Annotated[int, Field(description="Unique application ID in the database")]
    status: Annotated[RequestStatus, Field(description='Current status of the request')]
    created_at: Annotated[datetime, Field(description="Date and time the request was created",
                                 examples=["2026-08-11T18:46:00Z"])]


class SPartnershipsUpdate(BaseModel):
    status: Annotated[RequestStatus, Field(description='Change the current status of the request')]