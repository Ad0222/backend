from fastapi import FastAPI
from sqladmin import Admin
from starlette.middleware.sessions import SessionMiddleware

from .database import engine
from .admin_auth import AdminAuth
from .admin_views import ProjectAdmin, ClientAdmin

app = FastAPI()

app.add_middleware(
    SessionMiddleware,
    secret_key="SUPER_SECRET_KEY_123"
)

admin = Admin(
    app,
    engine,
    authentication_backend=AdminAuth()
)

admin.add_view(ProjectAdmin)
admin.add_view(ClientAdmin)
