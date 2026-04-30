from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import users, complaints, auth, payments
from app.db.database import engine, Base, SessionLocal
from app.db import models
from app.crud import users as crud_users

Base.metadata.create_all(bind=engine)

# Seed admin user
db = SessionLocal()
try:
    crud_users.seed_admin_user(db)
finally:
    db.close()

app = FastAPI(title="SmartStay API", description="SmartStay Apartment Management SaaS")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_cors_debug_header(request, call_next):
    if request.method == "OPTIONS":
        response = await call_next(request)
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Access-Control-Allow-Methods"] = "*"
        response.headers["Access-Control-Allow-Headers"] = "*"
        response.headers["X-CORS-Debug"] = "Active-Options"
        return response
    
    response = await call_next(request)
    response.headers["X-CORS-Debug"] = "Active-POST"
    if "Access-Control-Allow-Origin" not in response.headers:
        response.headers["Access-Control-Allow-Origin"] = "*"
    return response

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(complaints.router, prefix="/api/v1/complaints", tags=["Complaints"])
app.include_router(payments.router, prefix="/api/v1/payments", tags=["Payments"])

@app.get("/")
def read_root():
    return {"message": "Welcome to SmartStay API!"}
