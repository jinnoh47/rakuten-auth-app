from pydantic import BaseModel, Field


# Kept separate from SignInRequest intentionally —
# SignUp may later require fields like 'name' or 'confirm_password'
class SignUpRequest(BaseModel):
    email: str
    password: str = Field(..., min_length=8)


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