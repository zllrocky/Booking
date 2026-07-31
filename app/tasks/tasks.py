from datetime import datetime, timezone, timedelta
from sqlalchemy import select, update

from app.database import session_maker
from app.tasks.celery_worker import celery
from app.booking.models import BookingStatus, Bookings


@celery.task
def cancel_unpaid_booking(booking_id: str):

    with session_maker() as session:
        query = select(Bookings).filter_by(booking_id=booking_id)
        result = session.execute(query)
        booking = result.scalar_one_or_none()

        if booking and booking.status == BookingStatus.PENDING:
            update_query = (
                update(Bookings)
                .filter_by(booking_id=booking_id)
                .values(status=BookingStatus.CANCELLED)
            )

            session.execute(update_query)

            session.commit()

            print(f'✅ Reservation {booking_id} has been canceled')
        else:
            print(f'ℹ️ Reservation {booking_id} does not need to be canceled')



@celery.task
def check_and_cancel_bookings():

    with session_maker() as session:
        threshold = datetime.now(timezone.utc) - timedelta(minutes=35)

        query = select(Bookings).filter(
            Bookings.status == BookingStatus.PENDING,
            Bookings.created_at < threshold
        )
        result =  session.execute(query)
        bookings = result.scalars().all()

        for booking in bookings:
            update_query = (
                update(Bookings)
                .filter_by(booking_id=booking.booking_id)
                .values(status=BookingStatus.CANCELLED)
                )
            session.execute(update_query)

        session.commit()
