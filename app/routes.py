# from fastapi import APIRouter, UploadFile, File, Depends
# from sqlalchemy.orm import Session
# from .database import SessionLocal
# from . import models, schemas
# import shutil
# import os
# from fastapi import Form, HTTPException

# router = APIRouter()

# # DB Dependency
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # ================= PROJECTS =================
# @router.post("/projects")
# def add_project(
#     data: schemas.ProjectCreate,
#     image: UploadFile = File(...),
#     db: Session = Depends(get_db)
# ):
#     os.makedirs("uploads", exist_ok=True)
#     path = f"uploads/{image.filename}"

#     with open(path, "wb") as f:
#         shutil.copyfileobj(image.file, f)

#     project = models.Project(
#         name=data.name,
#         description=data.description,
#         image=path
#     )
#     db.add(project)
#     db.commit()
#     return {"message": "Project added"}

# @router.get("/projects")
# def get_projects(db: Session = Depends(get_db)):
#     return db.query(models.Project).all()


# # ================= CLIENTS =================
# @router.post("/clients")
# def add_client(
#     data: schemas.ClientCreate,
#     image: UploadFile = File(...),
#     db: Session = Depends(get_db)
# ):
#     os.makedirs("uploads", exist_ok=True)
#     path = f"uploads/{image.filename}"

#     with open(path, "wb") as f:
#         shutil.copyfileobj(image.file, f)

#     client = models.Client(
#         name=data.name,
#         description=data.description,
#         designation=data.designation,
#         image=path
#     )
#     db.add(client)
#     db.commit()
#     return {"message": "Client added"}

# @router.get("/clients")
# def get_clients(db: Session = Depends(get_db)):
#     return db.query(models.Client).all()


# # ================= CONTACT =================
# @router.post("/contact")
# def save_contact(
#     data: schemas.ContactCreate,
#     db: Session = Depends(get_db)
# ):
#     contact = models.Contact(**data.dict())
#     db.add(contact)
#     db.commit()
#     return {"message": "Contact saved"}


# # ================= NEWSLETTER (FIXED) =================
# @router.post("/newsletter")
# def subscribe_newsletter(
#     data: schemas.SubscriberCreate,
#     db: Session = Depends(get_db)
# ):
#     existing = db.query(models.Subscriber).filter(
#         models.Subscriber.email == data.email
#     ).first()

#     if existing:
#         return {"message": "Already subscribed"}

#     sub = models.Subscriber(email=data.email)
#     db.add(sub)
#     db.commit()
#     return {"message": "Subscribed successfully"}
from fastapi import APIRouter, UploadFile, File, Depends, Form, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models, schemas
import os, shutil

router = APIRouter()
ADMIN_KEY = "ADMIN123"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- PROJECTS ----------
@router.post("/admin/projects")
def add_project(
    name: str = Form(...),
    description: str = Form(...),
    image: UploadFile = File(...),
    admin_key: str = Form(...),
    db: Session = Depends(get_db)
):
    if admin_key != ADMIN_KEY:
        raise HTTPException(status_code=401)

    os.makedirs("uploads", exist_ok=True)
    path = f"uploads/{image.filename}"

    with open(path, "wb") as f:
        shutil.copyfileobj(image.file, f)

    project = models.Project(name=name, description=description, image=path)
    db.add(project)
    db.commit()
    return {"message": "Project added"}

@router.get("/projects")
def get_projects(db: Session = Depends(get_db)):
    return db.query(models.Project).all()

# ---------- CONTACT ----------
@router.post("/contact")
def save_contact(data: schemas.ContactCreate, db: Session = Depends(get_db)):
    db.add(models.Contact(**data.dict()))
    db.commit()
    return {"message": "Contact saved"}


# ---------- NEWSLETTER ----------
@router.post("/newsletter")
def newsletter(data: schemas.SubscriberCreate, db: Session = Depends(get_db)):
    if db.query(models.Subscriber).filter_by(email=data.email).first():
        return {"message": "Already subscribed"}

    db.add(models.Subscriber(email=data.email))
    db.commit()
    return {"message": "Subscribed"}
@router.post("/admin/clients")
def add_client(
    name: str = Form(...),
    description: str = Form(...),
    designation: str = Form(...),
    image: UploadFile = File(...),
    admin_key: str = Form(...),
    db: Session = Depends(get_db)
):
    if admin_key != ADMIN_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    os.makedirs("uploads", exist_ok=True)
    filename = image.filename.replace(" ", "_")
    path = f"uploads/{filename}"

    with open(path, "wb") as f:
        shutil.copyfileobj(image.file, f)

    client = models.Client(
        name=name,
        description=description,
        designation=designation,
        image=filename   # ⚠️ ONLY filename
    )

    db.add(client)
    db.commit()
    return {"message": "Client added successfully"}

@router.get("/clients")
def get_clients(db: Session = Depends(get_db)):
    return db.query(models.Client).all()