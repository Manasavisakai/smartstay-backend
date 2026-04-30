from pydantic import BaseModel, EmailStr, Field
from enum import Enum
from typing import Optional

class UserRole(str, Enum):
    admin = "admin"
    staff = "staff"
    resident = "resident"

class UserBase(BaseModel):
    name: str # fullName
    email: EmailStr
    role: UserRole
    phoneNumber: Optional[str] = None
    # Resident specific
    apartmentName: Optional[str] = None
    block: Optional[str] = None
    flatNumber: Optional[str] = None
    # Staff specific
    roleType: Optional[str] = None
    # Admin specific
    adminRole: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., max_length=72, description="Maximum length is 72 due to bcrypt limitation")

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True
