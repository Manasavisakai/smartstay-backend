from typing import List, Optional
from sqlalchemy.orm import Session
from app.db import models
from app.schemas.payment import PaymentCreate

def create_payment(db: Session, payment: PaymentCreate, user_id: int) -> models.Payment:
    db_payment = models.Payment(
        complaintId=payment.complaintId,
        amount=payment.amount,
        userId=user_id
    )
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def get_all_payments(db: Session) -> List[models.Payment]:
    return db.query(models.Payment).all()

def get_payments_by_user(db: Session, user_id: int) -> List[models.Payment]:
    return db.query(models.Payment).filter(models.Payment.userId == user_id).all()

def get_payments_by_complaints(db: Session, complaint_ids: List[int]) -> List[models.Payment]:
    return db.query(models.Payment).filter(models.Payment.complaintId.in_(complaint_ids)).all()
