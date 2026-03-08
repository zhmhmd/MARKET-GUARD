from fastapi import APIRouter, Depends, HTTPException
from schemas.auth import UserLogin, UserRegister, UserResponse
from sqlalchemy.orm import Session
from database import get_db
from models.auth import User, Role, UserRole
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse)
def register(user: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_password = hash_password(user.password)

    new_user = User(
        email=user.email,
        password_hash=hashed_password,
        full_name=user.full_name,
        phone=user.phone
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    default_role = db.query(Role).filter(Role.name == "buyer").first()
    if default_role:
        user_role = UserRole(
            user_id=new_user.id,
            role_id=default_role.id
        )
        db.add(user_role)
        db.commit()

    return new_user

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()
    if not existing_user or not verify_password(user.password, existing_user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    return {"message": "Login successful"}