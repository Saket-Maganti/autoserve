from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from app.core.database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    schedule = Column(String)      # e.g., "every 10 seconds"
    command = Column(String)       # Python function name
    status = Column(String, default="idle")  # idle, running, failed, success
    last_run = Column(DateTime, nullable=True)
    logs = Column(Text, default="")
    created_at = Column(DateTime, server_default=func.now())
