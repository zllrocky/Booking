import time
from uuid import UUID
import stripe
from fastapi import APIRouter, HTTPException, Request

from app.booking.dao import BookingDAO
from app.booking.models import BookingStatus
from app.config import settings

router = APIRouter(prefix='/payment', tags=['Payments'])

client = stripe.StripeClient(settings.STRIPE_SECRET_KEY)

YOUR_DOMAIN = 'http://localhost:8000'


async def create_checkout_session(booking_id: UUID):
    # 1. Поиск брони в базе данных
    booking = await BookingDAO.find_one_or_none(booking_id=booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Бронь не найдена")

    # 2. Перевод суммы в копейки/центы (Stripe принимает деньги в минимальных единицах)
    total_amount = int(booking.total_cost * 100)

    try:
        # 3. Создание сессии оплаты в Stripe
        checkout_session = client.v1.checkout.sessions.create(params={
            'line_items': [{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {'name': f'Booking #{booking_id}'},
                    'unit_amount': total_amount,
                },
                'quantity': 1,
            }],
            'mode': 'payment',
            'success_url': YOUR_DOMAIN + '/success.html',
            'metadata': {'booking_id': str(booking_id)},
            # Ссылка сгорит через 60 минут, если пользователь не оплатит
            'expires_at': int(time.time()) + (60 * 60)
        })
        return checkout_session.url
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post('/pay')
async def create_payments(booking_id: UUID):
    return await create_checkout_session(booking_id=booking_id)


@router.post('/webhook')
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature')

    # Проверка подлинности входящего запроса от Stripe
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")

    # Вспомогательная функция для безопасного извлечения ID брони
    def extract_booking_id(session_obj):
        metadata = getattr(session_obj, 'metadata', {})
        if isinstance(metadata, dict):
            return metadata.get('booking_id')
        return getattr(metadata, 'booking_id', None)

    # ВАРИАНТ 1: Успешная оплата
    if event.type == 'checkout.session.completed':
        session = event.data.object
        booking_id_str = extract_booking_id(session)

        if booking_id_str:
            await BookingDAO.update(
                filter_by={"booking_id": UUID(booking_id_str)},
                data={"status": BookingStatus.CONFIRMED}
            )
            print(f"✅ БРОНЬ {booking_id_str} ОПЛАЧЕНА И ПОДТВЕРЖДЕНА!")

    # ВАРИАНТ 2: Истекло время на оплату (30 минут)
    elif event.type == 'checkout.session.expired':
        session = event.data.object
        booking_id_str = extract_booking_id(session)

        if booking_id_str:
            await BookingDAO.update(
                filter_by={"booking_id": UUID(booking_id_str)},
                data={"status": BookingStatus.CANCELLED}
            )
            print(f"❌ ВРЕМЯ ВЫШЛО: Бронь {booking_id_str} отменена!")

    return {"status": "success"}