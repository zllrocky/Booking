from typing import Annotated

from pydantic import BaseModel, Field

from app.users.models import Role


class SAdminUpdateStatus(BaseModel):
    role: Annotated[Role, Field(description='Change roles')]


class SAdminUpdateIsActive(BaseModel):
    is_active: Annotated[bool, Field(description='Is the account active? '
                                        '(False if blocked, or True if unblocked)')]


