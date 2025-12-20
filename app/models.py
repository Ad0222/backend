from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(Text)
    image = Column(String)

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(Text)
    designation = Column(String)
    image = Column(String)

class Contact(Base):
    __tablename__ = "contacts"
    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    email = Column(String)
    mobile = Column(String)
    city = Column(String)

class Subscriber(Base):
    __tablename__ = "subscribers"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
