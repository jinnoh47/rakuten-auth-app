from datetime import datetime, timedelta, timezone

from passlib.context import CryptContext
import jwt

# --- 설정값 ---
SECRET_KEY = "OIU!@HOSD!@!#$"  # JWT 서명용 비밀키
ALGORITHM = "HS256"                                   # 서명 알고리즘
ACCESS_TOKEN_EXPIRE_MINUTES = 30                      # 토큰 유효시간

# --- 비밀번호 hash ---
# bcrypt: 단방향 hash 함수. 원본 복원 불가능
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """비밀번호 → hash 변환 (회원가입 시 사용)"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """입력된 비밀번호와 저장된 hash 비교 (로그인 시 사용)"""
    return pwd_context.verify(plain_password, hashed_password)


# --- JWT ---
def create_access_token(user_id: int) -> str:
    """
    JWT 토큰 생성.
    토큰 안에 user_id와 만료시간을 넣어서 서명.
    """
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(user_id),  # subject: 누구의 토큰인지
        "exp": expire,        # expiration: 언제 만료되는지
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token: str) -> int | None:
    """
    JWT 토큰 검증.
    유효하면 user_id 반환, 만료/위조면 None 반환.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload.get("sub"))
        return user_id
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, ValueError):
        return None