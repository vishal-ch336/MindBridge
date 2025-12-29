from fastapi import FastAPI
from app.core.config import settings
from app.routers import auth, mood, chat, dashboard

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

from fastapi.middleware.cors import CORSMiddleware

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(mood.router, prefix="/api/mood", tags=["mood"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["dashboard"])

@app.get("/")
def read_root():
    return {"message": "Welcome to MindBridge API"}
