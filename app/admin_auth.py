import os

if os.getenv("RENDER") != "true":
    from sqladmin.authentication import AuthenticationBackend

    class AdminAuth(AuthenticationBackend):
        async def login(self, request):
            form = await request.form()
            if form.get("username") == "admin" and form.get("password") == "admin":
                request.session.update({"token": "admin"})
                return True
            return False

        async def logout(self, request):
            request.session.clear()

        async def authenticate(self, request):
            return request.session.get("token") == "admin"
