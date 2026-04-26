from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    prompt = Column(Text)
    status = Column(String, default="pending")
    result = Column(Text, nullable=True)