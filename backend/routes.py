from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import SignUpRequest, SignInRequest, TokenResponse, UserResponse, MessageResponse
from auth import hash_password, verify_password, create_access_token, verify_token

# --- 라우터 생성 ---
router = APIRouter()

# Bearer token 추출기 (Header에서 "Authorization: Bearer xxx" 를 꺼냄)
security = HTTPBearer()


# -----------------------------------------------------------
# POST /api/auth/signup — 회원가입
# -----------------------------------------------------------
@router.post("/api/auth/signup", response_model=MessageResponse, status_code=201)
def signup(request: SignUpRequest, db: Session = Depends(get_db)):
    # 1. 이미 가입된 이메일인지 확인
    existing_user = db.query(User).filter(User.email == request.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # 2. 비밀번호 hash → 새 유저 생성
    new_user = User(
        email=request.email,
        hashed_password=hash_password(request.password),
    )

    # 3. DB에 저장
    db.add(new_user)
    db.commit()

    return {"message": "User created successfully"}


# -----------------------------------------------------------
# POST /api/auth/signin — 로그인
# -----------------------------------------------------------
@router.post("/api/auth/signin", response_model=TokenResponse)
def signin(request: SignInRequest, db: Session = Depends(get_db)):
    # 1. 이메일로 유저 찾기
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # 2. 비밀번호 검증
    if not verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # 3. JWT 발급
    token = create_access_token(user_id=user.id)
    return {"access_token": token, "token_type": "bearer"}


# -----------------------------------------------------------
# GET /api/me — 프로필 조회 (protected)
# -----------------------------------------------------------
@router.get("/api/me", response_model=UserResponse)
def get_me(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    # 1. 토큰 검증
    user_id = verify_token(credentials.credentials)
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    # 2. 유저 조회
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


# -----------------------------------------------------------
# POST /api/auth/signout — 로그아웃 (optional)
# -----------------------------------------------------------
@router.post("/api/auth/signout", response_model=MessageResponse)
def signout():
    # JWT는 stateless라서 서버에서 할 일이 없음
    # 실제 로그아웃은 프론트엔드에서 토큰 삭제
    return {"message": "Successfully signed out"}