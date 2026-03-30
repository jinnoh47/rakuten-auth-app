from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import SignUpRequest, SignInRequest, TokenResponse, UserResponse, MessageResponse
from auth import hash_password, verify_password, create_access_token, verify_token

router = APIRouter()
security = HTTPBearer()


@router.post("/api/auth/signup", response_model=MessageResponse, status_code=201)

# create new user if exists, return 409 conflict
def signup(request: SignUpRequest, db: Session = Depends(get_db)):
    email = request.email.lower().strip()

    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Email already registered")

    new_user = User(
        email=email,
        hashed_password=hash_password(request.password),
    )
    db.add(new_user)
    db.commit()
    return {"message": "User created successfully"}


@router.post("/api/auth/signin", response_model=TokenResponse)
#Verify credentials and return JWT. Same error for wrong email or password.
def signin(request: SignInRequest, db: Session = Depends(get_db)):
    
    # Use same error message for both cases to avoid leaking whether email exists
    user = db.query(User).filter(User.email == request.email.lower().strip()).first()
    if not user or not verify_password(request.password, user.hashed_password):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    token = create_access_token(user_id=user.id)
    return {"access_token": token, "token_type": "bearer"}


@router.get("/api/me", response_model=UserResponse)
#Return current user profile. Requires valid JWT in Authorization header.
def get_me(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
):
    user_id = verify_token(credentials.credentials)
    if user_id is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


# TODO: implement token blacklist for proper server-side logout
@router.post("/api/auth/signout", response_model=MessageResponse)
def signout():
    return {"message": "Successfully signed out"}