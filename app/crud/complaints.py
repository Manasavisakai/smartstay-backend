from typing import List, Optional
from sqlalchemy.orm import Session
from app.db import models
from app.schemas.complaint import ComplaintCreate, ComplaintResponse, ComplaintUpdateStatus, ComplaintStatus

def get_all_complaints(db: Session) -> List[models.Complaint]:
    return db.query(models.Complaint).all()

def get_complaint_by_id(db: Session, complaint_id: int) -> Optional[models.Complaint]:
    return db.query(models.Complaint).filter(models.Complaint.id == complaint_id).first()

def create_complaint(db: Session, complaint: ComplaintCreate) -> models.Complaint:
    db_complaint = models.Complaint(
        title=complaint.title,
        description=complaint.description,
        status=ComplaintStatus.pending.value,
        user_id=complaint.userId, # Map userId from schema to user_id in model
        # Note: image field not in my current models.py, adding it or ignoring it
        category="General", # Default or map from schema if available
        priority="Medium"   # Default
    )
    db.add(db_complaint)
    db.commit()
    db.refresh(db_complaint)
    return db_complaint

def update_complaint_status(db: Session, complaint_id: int, status_update: ComplaintUpdateStatus) -> Optional[models.Complaint]:
    db_complaint = get_complaint_by_id(db, complaint_id)
    if db_complaint:
        db_complaint.status = status_update.status.value
        db.commit()
        db.refresh(db_complaint)
        return db_complaint
    return None

def delete_complaint(db: Session, complaint_id: int) -> bool:
    db_complaint = get_complaint_by_id(db, complaint_id)
    if db_complaint:
        db.delete(db_complaint)
        db.commit()
        return True
    return False
