from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.user import UserCreate, UserResponse, UserRole
from app.schemas.auth import Login, Token, GoogleLogin
from app.crud import users as crud_users
from app.core import auth
from app.db.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    print(f"Registering user: {user.email}")
    existing_user = crud_users.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    crud_users.create_user(db, user)
    
    # Return JWT
    access_token = auth.create_access_token(data={"sub": user.email, "role": user.role.value})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
def login(login_data: Login, db: Session = Depends(get_db)):
    print(f"Login attempt for: {login_data.email}")
    user = crud_users.get_user_by_email(db, login_data.email)
    if not user or not auth.verify_password(login_data.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    access_token = auth.create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/google", response_model=Token)
def google_login(google_data: GoogleLogin, db: Session = Depends(get_db)):
    user = crud_users.get_user_by_email(db, google_data.email)
    
    if not user:
        # Mock create a resident user if they don't exist
        mock_password = "OAUTH_LOGIN"
        new_user = UserCreate(
            name=google_data.name, 
            email=google_data.email, 
            role=UserRole.resident, 
            password=mock_password
        )
        crud_users.create_user(db, new_user)
        role = UserRole.resident.value
    else:
        role = user.role
    
    access_token = auth.create_access_token(data={"sub": google_data.email, "role": role})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=UserResponse)
def get_current_user_profile(current_user = Depends(auth.get_current_user)):
    return current_user
