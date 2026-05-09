from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserSignup, UserLogin, UserResponse

from passlib.context import CryptContext
from fastapi.responses import RedirectResponse

# ---------------- SECURITY (ARGON2) ----------------
pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

def hash_password(password: str):
    return pwd_context.hash(password.strip())

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password.strip(), hashed_password)


router = APIRouter(prefix="/auth", tags=["Authentication"])


# ---------------- SIGNUP ----------------
@router.post("/signup", response_model=UserResponse)
def signup(user: UserSignup, db: Session = Depends(get_db)):

    # check existing user
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ---------------- LOGIN ----------------
# @router.post("/login")
# def login(user: UserLogin, db: Session = Depends(get_db)):

#     db_user = db.query(User).filter(User.email == user.email).first()

#     if not db_user:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid email or password"
#         )

#     if not verify_password(user.password, db_user.password):
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Invalid email or password"
#         )

#     # Redirect to welcome page
#     return RedirectResponse(
#         url=f"/auth/welcome/{db_user.id}",
#         status_code=303
#     )
@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # ✅ JSON response (IMPORTANT)
    return {
        "id": db_user.id,
        "username": db_user.username,
        "email": db_user.email
    }

# ---------------- WELCOME ----------------
@router.get("/welcome/{user_id}")
def welcome(user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "message": f"Welcome {user.username}",
        "email": user.email
    }