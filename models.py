from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from database import Base

class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    object_name = Column(String, nullable=False)
    object_type = Column(String, nullable=False)
    address = Column(String, nullable=False)
    area = Column(String)
    goal = Column(String, nullable=False)
    urgency = Column(String, nullable=False)
    notes = Column(Text)

    contact_name = Column(String, nullable=False)
    contact = Column(String, nullable=False)
