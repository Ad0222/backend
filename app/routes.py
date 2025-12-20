from fastapi import APIRouter, UploadFile, File, Depends, Form, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models, schemas
import os, shutil

router = APIRouter()
ADMIN_KEY = "ADMIN123"
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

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
        raise HTTPException(status_code=401, detail="Unauthorized")
    filename = image.filename.replace(" ", "_")
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, "wb") as f:
        shutil.copyfileobj(image.file, f)
    project = models.Project(name=name, description=description, image=filename)
    db.add(project)
    db.commit()
    return {"message": "Project added"}

@router.get("/projects")
def get_projects(db: Session = Depends(get_db)):
    return db.query(models.Project).all()

# ---------- CLIENTS ----------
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
    filename = image.filename.replace(" ", "_")
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, "wb") as f:
        shutil.copyfileobj(image.file, f)
    client = models.Client(name=name, description=description, designation=designation, image=filename)
    db.add(client)
    db.commit()
    return {"message": "Client added successfully"}

@router.get("/clients")
def get_clients(db: Session = Depends(get_db)):
    return db.query(models.Client).all()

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
