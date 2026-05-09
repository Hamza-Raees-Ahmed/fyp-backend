from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserSignup as UserCreate, UserResponse

# from app.schemas.user import UserCreate, UserResponse

# router = APIRouter(prefix="/users", tags=["Users"])

# @router.post("/", response_model=UserResponse)
# def create_user(user: UserCreate, db: Session = Depends(get_db)):
#     db_user = User(**user.model_dump())
#     db.add(db_user)
#     db.commit()
#     db.refresh(db_user)


#     return db_user


# @router.get("/", response_model=list[UserResponse])
# def get_users(db: Session = Depends(get_db)):
#     return db.query(User).all()


# account user get from db
router = APIRouter(prefix="/user", tags=["User"])


@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": user.id,
        "name": user.username,
        "email": user.email
        # ❌ password intentionally not returned
    }