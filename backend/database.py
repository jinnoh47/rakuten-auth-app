from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# --- DB 설정 ---
# SQLite: 파일 하나가 DB 전체. 나중에 PostgreSQL로 바꾸려면 이 줄만 수정하면 됨
DATABASE_URL = "sqlite:///./app.db"

# engine = DB와의 연결 통로 (pandas의 connection 같은 것)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # SQLite 전용 옵션
)

# session = DB와 대화하는 창구 (query 보내고 결과 받는 곳)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# Base = 모든 테이블의 부모 클래스 (다음 파일에서 사용)
Base = declarative_base()


def get_db():
    """
    API 요청마다 DB session을 하나 열고, 끝나면 닫는 함수.
    FastAPI의 Depends()에서 사용됨.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()