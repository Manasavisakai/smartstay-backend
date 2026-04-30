from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from app.schemas.complaint import ComplaintCreate, ComplaintResponse, ComplaintUpdateStatus
from app.crud import complaints as crud_complaints
from app.core import auth
from app.db.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/", response_model=List[ComplaintResponse])
def read_complaints(db: Session = Depends(get_db)):
    return crud_complaints.get_all_complaints(db)

@router.post("/", response_model=ComplaintResponse, status_code=status.HTTP_201_CREATED)
def create_complaint(complaint: ComplaintCreate, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    # Overwrite the user ID for security, matching their token
    complaint.userId = current_user.id
    return crud_complaints.create_complaint(db, complaint)

@router.patch("/{complaint_id}/status", response_model=ComplaintResponse)
def update_complaint_status(complaint_id: int, status_update: ComplaintUpdateStatus, db: Session = Depends(get_db), current_user = Depends(auth.require_admin_or_staff)):
    updated = crud_complaints.update_complaint_status(db, complaint_id, status_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return updated

@router.delete("/{complaint_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_complaint(complaint_id: int, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    complaint = crud_complaints.get_complaint_by_id(db, complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    
    if complaint.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You can only delete your own complaints")
        
    crud_complaints.delete_complaint(db, complaint_id)
    return None
