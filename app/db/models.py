from sqlalchemy import Column, Integer, String, Enum, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from .database import Base
import enum
import datetime

class UserRole(str, enum.Enum):
    admin = "admin"
    staff = "staff"
    resident = "resident"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String) # Stored as string to match existing logic
    phoneNumber = Column(String, nullable=True)
    
    # Resident specific
    apartmentName = Column(String, nullable=True)
    block = Column(String, nullable=True)
    flatNumber = Column(String, nullable=True)
    
    # Staff specific
    roleType = Column(String, nullable=True)
    
    # Admin specific
    adminRole = Column(String, nullable=True)

class ComplaintStatus(str, enum.Enum):
    pending = "pending"
    in_progress = "in_progress"
    resolved = "resolved"

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    status = Column(String, default="pending")
    category = Column(String)
    priority = Column(String)
    
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User")

    @property
    def userId(self):
        return self.user_id

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    complaintId = Column(Integer, ForeignKey("complaints.id"))
    userId = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    status = Column(String, default="paid")
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    complaint = relationship("Complaint")
    user = relationship("User")
