from pydantic import BaseModel, EmailStr

class ProjectCreate(BaseModel):
    name: str
    description: str

class ClientCreate(BaseModel):
    name: str
    description: str
    designation: str

class ContactCreate(BaseModel):
    full_name: str
    email: EmailStr
    mobile: str
    city: str

class SubscriberCreate(BaseModel):
    email: EmailStr
