import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:Amit@localhost:5432/flipr_db"  # fallback for local dev
)
