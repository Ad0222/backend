# app/main.py
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from .database import Base, engine
from .routes import router
from .admin_auth import AdminAuth
from sqladmin import Admin
from .admin import ProjectAdmin, ClientAdmin

# ----------------------------
# CREATE DATABASE TABLES
# ----------------------------
Base.metadata.create_all(bind=engine)

# ----------------------------
# FASTAPI APP
# ----------------------------
app = FastAPI(title="My Project API")

# ----------------------------
# CORS
# ----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # production me domain set karo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# SESSION MIDDLEWARE
# ----------------------------
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SESSION_SECRET", "fallback_session_secret")
)

# ----------------------------
# API ROUTES
# ----------------------------
app.include_router(router)

# ----------------------------
# STATIC FILES
# ----------------------------
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# ----------------------------
# ADMIN PANEL
# ----------------------------
authentication_backend = AdminAuth(
    secret_key=os.getenv("ADMIN_SECRET", "fallback_admin_secret")
)
admin = Admin(app, engine, authentication_backend=authentication_backend)
admin.add_view(ProjectAdmin)
admin.add_view(ClientAdmin)

# ----------------------------
# HEALTHCHECK (Optional)
# ----------------------------
@app.get("/health")
def health():
    return {"status": "ok"}
