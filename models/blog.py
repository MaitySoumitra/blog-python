from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from models.base import Base

class Blog(Base):
    __tablename__="blogs"
    id=Column(Integer, primary_key=True, index=True)
    title=Column(String, nullable=False)
    description=Column(String, nullable=False)
    image=Column(String, nullable=True)
    user_id=Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at=Column(DateTime(timezone=True), default=func.now())
    updated_at=Column(DateTime(timezone=True), default=func.now(), onupdate=func.now())
    owner=relationship("User", back_populates="blogs")
