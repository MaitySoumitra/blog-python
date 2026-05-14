from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from models.base import Base

class User(Base):
    __tablename__="users"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String, nullable=False )
    email=Column(String, nullable=False)
    password=Column(String,unique=True, nullable=False, index=True)
    created_at=Column(DateTime(timezone=True), default=func.now())
    updated_at=Column(DateTime(timezone=True), default=func.now(), onupdate=func.now())
    blogs=relationship("Blog", back_populates="owner", cascade="all, delete")
    