from pydantic import BaseModel, Field,field_validator
import re


# Kept separate from SignInRequest intentionally —
# SignUp may later require fields like 'name' or 'confirm_password'
class SignUpRequest(BaseModel):
    email: str
    password: str = Field(..., min_length=8)

    @field_validator("password")
    @classmethod
    def check_complexity(cls, v):
        if not re.search(r"[A-Z]", v):
            raise ValueError("Password needs at least one uppercase letter")
        if not re.search(r"[0-9]", v):
            raise ValueError("Password needs at least one number")
        return v


class SignInRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    message: str