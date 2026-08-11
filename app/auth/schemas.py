from typing import Annotated, Literal

from pydantic import BaseModel, Field, EmailStr


class SToken(BaseModel):
    access_token: Annotated[str, Field(description="Generated JWT access token")]
    token_type: Annotated[Literal["bearer"], Field(description="Token type ('bearer')")]

class STokenData(BaseModel):
    email: Annotated[EmailStr, Field(description="User's email address, extracted from the token")]

