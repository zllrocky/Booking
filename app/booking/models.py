from uuid import UUID, uuid4
from datetime import date, datetime
import enum
from decimal import Decimal

from sqlalchemy import ForeignKey, func, Numeric, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING

from app.database import Base

if TYPE_CHECKING:
    from app.users.models import Users
    from app.rooms.models import Rooms



class BookingStatus(enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Bookings(Base):
    __tablename__ = 'bookings'

    booking_id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    room_id: Mapped[UUID] = mapped_column(ForeignKey('rooms.room_id'))
    user_id: Mapped[UUID] = mapped_column(ForeignKey('users.id'))
    date_from: Mapped[date]
    date_to: Mapped[date]
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    total_cost: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    total_days: Mapped[int]
    status: Mapped[BookingStatus] = mapped_column(default=BookingStatus.PENDING)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True) ,server_default=func.now())

    user: Mapped["Users"] = relationship(back_populates="bookings")
    room: Mapped["Rooms"] = relationship(back_populates="bookings")