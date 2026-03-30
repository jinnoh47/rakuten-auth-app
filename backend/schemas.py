from pydantic import BaseModel, Field
# Pydantic models for request and response validation

class SignUpRequest(BaseModel):
    email: str
    password: str = Field(..., min_length=8) # for minimum password length validation can add extra password validation rules 
class SignInRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# creating Pydantic model from ORM objects
class UserResponse(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    message: str