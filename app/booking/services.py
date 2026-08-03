from uuid import UUID
from datetime import datetime
from fastapi import HTTPException

from app.payments.stripe_service import create_checkout_session, \
    get_booking_data_for_email
from app.tasks.tasks import cancel_unpaid_booking, send_booking_confirmation_email, \
    send_user_cancel_email
from app.booking.dao import BookingDAO, BookingStatus
from app.booking.schemas import SAddBooking, SBooking, SUpdateBooking
from app.rooms.dao import RoomsDAO
from app.users.dao import UsersDAO


async def get_bookings_for_id(booking_id: UUID, user_id: UUID) -> SBooking:
    result = await BookingDAO.find_one_or_none(booking_id=booking_id, user_id=user_id)
    if not result:
        raise HTTPException(status_code=404, detail='Not found')
    return result


async def get_all_user_bookings(user_id: UUID) -> list[SBooking]:
    return await BookingDAO.find_all(user_id=user_id)


async def add_bookings(user_id: UUID, booking_data: SAddBooking) -> SBooking:
    booking_dict = booking_data.model_dump()
    total_days = (booking_data.date_to - booking_data.date_from).days
    room = await RoomsDAO.find_one_or_none(room_id=booking_data.room_id)
    if not room:
        raise HTTPException(status_code=404, detail='Room not found')

    existing_booking = await BookingDAO.check_overbooking(
        room_id=booking_data.room_id,
        date_from=booking_data.date_from,
        date_to=booking_data.date_to
    )
    if existing_booking:
        raise HTTPException(status_code=409, detail='The room is already booked for these dates')

    total_cost = total_days * room.price
    new_booking = await BookingDAO.add(user_id=user_id, **booking_dict,price=room.price,
                                total_days=total_days,  total_cost=total_cost)

    cancel_unpaid_booking.apply_async(args=[new_booking.booking_id], countdown=30 * 60)

    user = await UsersDAO.find_one_or_none(id=user_id)
    payment_url = await create_checkout_session(new_booking.booking_id)

    booking_dict['total_days'] = total_days
    booking_dict['total_cost'] = total_cost
    booking_dict['room_name'] = room.name

    send_booking_confirmation_email.apply_async(
        args=[booking_dict, user.email, payment_url])

    return new_booking


async def patch_booking(booking_id: UUID, user_id: UUID, booking_data: SUpdateBooking) -> SBooking:
    existing_booking = await BookingDAO.find_one_or_none(booking_id=booking_id, user_id=user_id)
    if not existing_booking:
        raise HTTPException(status_code=404, detail='Booking not found')

    overbooking = await BookingDAO.check_overbooking(
        room_id=existing_booking.room_id,
        date_from=booking_data.date_from,
        date_to=booking_data.date_to,
        booking_id=booking_id
    )
    if overbooking:
        raise HTTPException(status_code=409,
                            detail='Room is already booked for these dates')

    booking_dict = booking_data.model_dump(exclude_unset=True)
    update_booking = await BookingDAO.update(filter_by={'booking_id': booking_id, 'user_id': user_id},
                                        data=booking_dict)
    return update_booking


async def change_status_for_id (booking_id: UUID, user_id: UUID, new_status: BookingStatus) -> SBooking:
    existing_booking = await BookingDAO.find_one_or_none(booking_id=booking_id, user_id=user_id)
    if not existing_booking:
        raise HTTPException(status_code=404, detail='Booking not found')

    if existing_booking.status == BookingStatus.CANCELLED:
        raise HTTPException(status_code=400, detail='Booking is already cancelled')

    if existing_booking.status == BookingStatus.CONFIRMED and new_status == BookingStatus.CANCELLED:
        today = datetime.now().date()
        time_left = existing_booking.date_from - today
        if time_left.days <= 2:
            raise HTTPException(status_code=400,
                                detail='Bookings cannot be cancelled less than 2 days in advance')

    result = await BookingDAO.update(filter_by={'booking_id': booking_id, 'user_id': user_id},
                                     data={'status': new_status})

    if new_status == BookingStatus.CANCELLED:

        booking_data = await get_booking_data_for_email(booking_id)
        send_user_cancel_email.apply_async(
            args=[booking_data, booking_data['user_email']])

    return result

