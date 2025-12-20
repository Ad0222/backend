# # from fastapi import FastAPI
# # from fastapi.middleware.cors import CORSMiddleware
# # from fastapi.staticfiles import StaticFiles
# # from .database import Base, engine
# # from .routes import router

# # Base.metadata.create_all(bind=engine)

# # app = FastAPI()

# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["http://localhost:5173"],
# #     allow_credentials=True,
# #     allow_methods=["*"],
# #     allow_headers=["*"],
# # )

# # app.include_router(router)
# # app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.staticfiles import StaticFiles
# from .database import Base, engine
# from .routes import router

# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.include_router(router)
# app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
# from sqladmin import Admin
from .admin_auth import AdminAuth
from sqladmin import Admin
from .database import engine
from .routes import router
from .admin import ProjectAdmin, ClientAdmin
from starlette.middleware.sessions import SessionMiddleware
app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    SessionMiddleware,
    secret_key="SUPER_SECRET_KEY"
)

# API Routes
app.include_router(router)

# Uploads
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
authentication_backend = AdminAuth(secret_key="SUPER_SECRET_ADMIN_KEY")
# 🔥 ADMIN PANEL
admin = Admin(app, engine,authentication_backend=authentication_backend)
admin.add_view(ProjectAdmin)
admin.add_view(ClientAdmin)
