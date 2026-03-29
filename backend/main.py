from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from routes import router

# --- DB 테이블 생성 ---
# 서버 시작할 때 models.py에 정의한 테이블이 없으면 자동 생성
Base.metadata.create_all(bind=engine)

# --- FastAPI 앱 생성 ---
app = FastAPI(title="Auth App")

# --- CORS 설정 ---
# 프론트엔드(React)가 다른 포트에서 돌아가므로, 요청을 허용해줘야 함
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React 개발 서버 주소
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 라우터 등록 ---
app.include_router(router)
