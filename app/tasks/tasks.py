from datetime import datetime, timezone, timedelta
from sqlalchemy import select, update
from pydantic import EmailStr
import smtplib

from app.config import settings
from app.database import session_maker
from app.tasks.celery_worker import celery
from app.booking.models import BookingStatus, Bookings
from app.tasks.email_templates import create_booking_confirmation_template, \
    create_success_payment_template, create_user_cancel_template, \
    create_cancel_payment_template


def send_email(msg_content):
    with smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT) as server:
        server.login(settings.SMTP_USER, settings.SMTP_PASS)
        server.send_message(msg_content)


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


@celery.task
def send_booking_confirmation_email(
    booking: dict,
    client_email: EmailStr,
    payment_url: str,
):
    email_to_send = settings.SMTP_USER
    msg_content = create_booking_confirmation_template(booking, email_to_send, payment_url)

    send_email(msg_content)

    print(f'Successfully send email message to {email_to_send}')


@celery.task
def send_email_for_successful(
    booking: dict,
    client_email: EmailStr,
):
    email_to_send = settings.SMTP_USER
    msg_content = create_success_payment_template(booking, email_to_send)

    send_email(msg_content)

    print(f'Successfully send email message to {email_to_send}')


@celery.task
def send_user_cancel_email(booking: dict,
                           client_email: EmailStr
):
    email_to_send = settings.SMTP_USER
    msg_content = create_user_cancel_template(booking, email_to_send)

    send_email(msg_content)

    print(f'Successfully sent user cancellation email to {email_to_send}')


@celery.task
def send_expired_booking_email(booking: dict,
                               client_email: EmailStr
):
    email_to_send = settings.SMTP_USER
    msg_content = create_cancel_payment_template(booking, email_to_send)

    send_email(msg_content)

    print(f'Successfully sent expiration email to {email_to_send}')