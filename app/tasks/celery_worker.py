from celery import Celery
from celery.schedules import crontab

from app.config import settings
from app.users.models import Users
from app.hotels.models import Hotels
from app.rooms.models import Rooms
from app.booking.models import Bookings
from app.partnerships.models import PartnershipsRequests


celery = Celery(
    "tasks",
    broker=f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}",
    include=["app.tasks.tasks"]
)


celery.conf.beat_schedule = {
    'cancel-old-bookings-every-15-minutes': {
        'task': 'app.tasks.tasks.check_and_cancel_bookings',
        'schedule': crontab(minute='*/15'),
    },
}