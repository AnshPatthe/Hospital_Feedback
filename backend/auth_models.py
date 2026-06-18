from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Optional
from enum import Enum


class RoleEnum(str, Enum):
    ADMIN = "admin"
    SUPERADMIN = "superadmin"


class AdminUser(BaseModel):

    id: Optional[str] = Field(None, alias="_id")

    email: EmailStr

    hashed_password: str

    full_name: str

    role: RoleEnum = RoleEnum.ADMIN

    is_active: bool = True

    email_verified: bool = False

    verification_token: Optional[str] = None

    verification_token_expires: Optional[datetime] = None

    password_reset_token: Optional[str] = None

    password_reset_token_expires: Optional[datetime] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)

    created_by: Optional[str] = None

    last_login: Optional[datetime] = None


    class Config:

        allow_population_by_field_name = True

        use_enum_values = True



class AdminCreate(BaseModel):

    email: EmailStr

    full_name: str

    role: RoleEnum = RoleEnum.ADMIN



class AdminUpdate(BaseModel):

    full_name: Optional[str] = None

    role: Optional[RoleEnum] = None
    is_active: Optional[bool] = None

class AdminLogin(BaseModel):
    email: EmailStr
    password: str

class AdminConfirmEmail(BaseModel):
    token: str
    password: str

class PasswordResetRequest(BaseModel):
    email: EmailStr

class PasswordReset(BaseModel):
    token: str
    new_password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user: dict

class AdminResponse(BaseModel):
    id: Optional[str] = None
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    email_verified: bool
    created_at: datetime
    created_by: Optional[str] = None
    last_login: Optional[datetime] = None