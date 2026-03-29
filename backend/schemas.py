from pydantic import BaseModel, EmailStr, Field


# --- 요청 (Request) ---

class SignUpRequest(BaseModel):
    """회원가입할 때 프론트엔드가 보내는 데이터"""
    email: str = Field(..., examples=["user@example.com"])
    password: str = Field(..., min_length=8, examples=["securepass123"])


class SignInRequest(BaseModel):
    """로그인할 때 프론트엔드가 보내는 데이터"""
    email: str = Field(..., examples=["user@example.com"])
    password: str = Field(..., examples=["securepass123"])


# --- 응답 (Response) ---

class TokenResponse(BaseModel):
    """로그인 성공 시 돌려주는 데이터"""
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    """GET /api/me 에서 돌려주는 유저 정보"""
    id: int
    email: str

    class Config:
        from_attributes = True  # SQLAlchemy 모델 → 이 형태로 자동 변환 허용


class MessageResponse(BaseModel):
    """일반 성공/에러 메시지"""
    message: str