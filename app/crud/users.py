from typing import List, Optional
from sqlalchemy.orm import Session
from app.db import models
from app.schemas.user import UserCreate, UserResponse
from app.core.auth import get_password_hash

def get_all_users(db: Session) -> List[models.User]:
    return db.query(models.User).all()

def get_user_by_id(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: UserCreate) -> models.User:
    print(f"Creating DB user for: {user.email}")
    role_val = user.role.value if hasattr(user.role, 'value') else str(user.role)
    db_user = models.User(
        name=user.name,
        email=user.email,
        role=role_val,
        password=get_password_hash(user.password),
        phoneNumber=user.phoneNumber,
        apartmentName=user.apartmentName,
        block=user.block,
        flatNumber=user.flatNumber,
        roleType=user.roleType,
        adminRole=user.adminRole
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int) -> bool:
    db_user = get_user_by_id(db, user_id)
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False

def seed_admin_user(db: Session):
    if not get_user_by_email(db, "admin@smartstay.com"):
        admin_user = UserCreate(
            name="Admin User",
            email="admin@smartstay.com",
            password="password",
            role="admin",
            adminRole="Super Admin"
        )
        create_user(db, admin_user)
