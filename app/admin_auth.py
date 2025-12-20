from sqladmin.authentication import AuthenticationBackend
from fastapi import Request
from starlette.responses import RedirectResponse

# HARDCODED ADMIN (simple & enough for assignment)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


class AdminAuth(AuthenticationBackend):
    async def login(self, request: Request) -> bool:
        form = await request.form()
        username = form.get("username")
        password = form.get("password")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            request.session["admin"] = True
            return True

        return False

    async def logout(self, request: Request) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: Request):
        if request.session.get("admin"):
            return True

        return RedirectResponse(url="/admin/login")
