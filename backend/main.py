from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from routes import router

# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Include API routes from routes.py
app.include_router(router)