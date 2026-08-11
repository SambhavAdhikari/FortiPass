from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.password import router as password_router

app = FastAPI(
    title="FortiPass API",
    version="1.0.0",
    description="Password Strength & Leak Analyzer",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # We'll restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(password_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to FortiPass API 🚀"
    }