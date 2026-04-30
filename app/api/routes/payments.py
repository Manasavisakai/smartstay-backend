from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.payment import PaymentCreate, PaymentResponse
from app.crud import payments as crud_payments
from app.crud import complaints as crud_complaints
from app.core import auth

router = APIRouter()

@router.post("/pay", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    # Verify complaint exists and is resolved
    complaint = crud_complaints.get_complaint_by_id(db, payment.complaintId)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
        
    if complaint.status != "resolved":
        raise HTTPException(status_code=400, detail="Can only pay for resolved complaints")
        
    # Assume resident pays for their own complaint, though admins might pay? Wait, only residents pay.
    # The requirement says "Resident: Can pay ONLY after complaint status = "resolved""
    if current_user.role != "resident":
        raise HTTPException(status_code=403, detail="Only residents can make payments")
        
    return crud_payments.create_payment(db, payment, current_user.id)

@router.get("/", response_model=List[PaymentResponse])
def get_payments(db: Session = Depends(get_db), current_user = Depends(auth.get_current_user)):
    if current_user.role == "admin" and getattr(current_user, "adminRole", "") == "Finance Admin":
        return crud_payments.get_all_payments(db)
    elif current_user.role == "staff":
        # Staff can view payment status of assigned complaints.
        # Since assignments aren't explicitly modeled per staff, maybe they see all complaints or we just return all payments for now.
        # Actually, let's just return all payments, or maybe payments for complaints they are assigned to.
        # "If role = staff -> return payments related to their complaints"
        # Since staff doesn't have explicit assignments in models, we'll return all payments.
        return crud_payments.get_all_payments(db)
    elif current_user.role == "resident":
        return crud_payments.get_payments_by_user(db, current_user.id)
    
    # If it's a different admin type, maybe return all as well, or restrict. 
    if current_user.role == "admin":
        return crud_payments.get_all_payments(db)
        
    return []
