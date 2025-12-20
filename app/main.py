from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .database import engine, Base
from .routes import router
import os

Base.metadata.create_all(bind=engine)

app = FastAPI()

# ---------- CORS ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- ROUTES ----------
app.include_router(router)

# ---------- UPLOADS ----------
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# ---------- ROOT ----------
@app.get("/")
def root():
    return {"message": "Backend is live!"}

# ---------- SQLADMIN DEV ONLY ----------
IS_RENDER = os.getenv("RENDER") == "true"
if not IS_RENDER:
    from sqladmin import Admin
    from .admin_auth import AdminAuth
    from .admin import ProjectAdmin, ClientAdmin

    authentication_backend = AdminAuth(secret_key="SUPER_SECRET_ADMIN_KEY")
    admin = Admin(app, engine, authentication_backend=authentication_backend)
    admin.add_view(ProjectAdmin)
    admin.add_view(ClientAdmin)
