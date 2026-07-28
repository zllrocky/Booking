from fastapi import APIRouter
from uuid import UUID
from datetime import date

from app.admin.services import update_status_for_id, get_all_users_for_admin, \
    update_status_for_bool, get_all_info_for_users_and_bookings, get_all_bookings, \
    get_all_hotels_with_owners
from app.dependencies import DependsAdmin
from app.admin.schemas import SAdminUpdateStatus, SAdminUpdateIsActive
from app.hotels.schemas import SHotelWithOwner
from app.users.schemas import SUserRead, SUserWithBookings
from app.booking.models import BookingStatus
from app.booking.schemas import SBooking

router = APIRouter(prefix='/admin', tags=['Admins'])


@router.patch('/users/{user_id}/role', summary='[ADMIN] Change users role',
              description='**Access:** Administrators.<br>'
                          'Updates the role of a specific user. Expected roles: `user`, `owner`, `admin`.')
async def update_status_role(user_id: UUID,
                             admin_data: SAdminUpdateStatus,
                             _ : DependsAdmin) -> SUserRead:
    return await update_status_for_id(user_id=user_id, admin_data=admin_data)


@router.get('/users', summary='[ADMIN] Get a list of all users',
            description='**Access:** Administrators.<br>'
                        'Returns a paginated list of all registered users in the system.')
async def get_all_users(_ : DependsAdmin,
                        limit: int = 50,
                        offset: int = 0) -> list[SUserRead]:
    return await get_all_users_for_admin(limit=limit, offset=offset)


@router.patch('/users/{user_id}/status', summary='[ADMIN] Change user status (Ban/Unban)',
              description='**Access:** Administrators.<br>'
                          'Activates or deactivates a user account by toggling the is_active flag (`true`/`false`)')
async def update_status_bool(user_id: UUID,
                             admin_data: SAdminUpdateIsActive,
                             _ : DependsAdmin) -> SUserRead:
    return await update_status_for_bool(user_id=user_id, admin_data=admin_data)


@router.get('/users/{user_id}', summary='[ADMIN] Get detailed user profile',
            description='**Access:** Administrators.<br>'
                        'Returns full profile information for a specific user,'
                        ' including their complete booking history.')
async def get_all_info_for_users(user_id: UUID, _ : DependsAdmin) -> SUserWithBookings:
    return await get_all_info_for_users_and_bookings(user_id=user_id)


@router.get('/bookings', summary='[ADMIN] Get all bookings',
            description='**Access:** Administrators.<br>'
                        'Retrieves a global list of all bookings in the system.<br>'
                        'Supports pagination (limit, offset) and optional filtering by'
                        ' booking status and date ranges.')
async def get_all_bookings_for_admin(_ : DependsAdmin,
                                     limit: int = 50,
                                     offset: int = 0,
                                     status: BookingStatus | None = None,
                                     date_from: date | None = None,
                                     date_to: date | None = None,
                                     ) -> list[SBooking]:
    return await get_all_bookings(limit=limit, offset=offset,
                                  status=status, date_from=date_from,
                                  date_to=date_to)


@router.get('/hotels', summary='[ADMIN] Get a list of all hotels with owners',
            description='**Access:** Administrators.<br>'
                        'Retrieves a global list of all hotels with their owner details.<br>'
                        'Supports pagination (limit, offset).')
async def get_all_hotels_and_owner_for_admin(_ : DependsAdmin,
                                             limit: int = 50,
                                             offset: int = 0) -> list[SHotelWithOwner]:
    return await get_all_hotels_with_owners(limit=limit, offset=offset)