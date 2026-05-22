from sqlalchemy import Column, Integer, String
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index = True)
    username = Column(String(255), unique = True)
    email = Column(String(255), unique = True)
    hashed_password = Column(String(255))

class PDFDocument(Base):
    __tablename__ = "pdf_documents"

    id = Column(Integer, primary_key=True, index = True)
    filename = Column(String(255))  
    owner = Column(String(255))  