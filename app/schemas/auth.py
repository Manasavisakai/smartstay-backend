from pydantic import BaseModel, EmailStr, Field

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: str | None = None

class Login(BaseModel):
    email: EmailStr
    password: str = Field(..., max_length=72, description="Maximum length is 72 due to bcrypt limitation")

class GoogleLogin(BaseModel):
    email: EmailStr
    name: str
