# # app/routes/solar_system.py

# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from app.database import get_db
# from app.models.user import User
# from app.models.user_solar_system import UserSolarSystem
# from app.schemas.solarSystem import SolarSystemCreate

# router = APIRouter(prefix="/solar-system", tags=["Solar System"])


# @router.post("/add")
# def add_solar_system(data: SolarSystemCreate, db: Session = Depends(get_db)):

#     user = db.query(User).filter(User.id == data.user_id).first()

#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     system = UserSolarSystem(**data.dict())

#     db.add(system)
#     db.commit()
#     db.refresh(system)

#     return {
#         "message": "Solar system saved successfully",
#         "data": system
#     }

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.user_solar_system import UserSolarSystem
from app.schemas.solarSystem import SolarSystemCreate
from app.schemas.solarSystem import SolarSystemUpdate
router = APIRouter(prefix="/solar-system", tags=["Solar System"])


@router.post("/add")
def add_solar_system(data: SolarSystemCreate, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == data.user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    system = UserSolarSystem(**data.model_dump())

    db.add(system)
    db.commit()
    db.refresh(system)

    return {
        "message": "Solar system saved successfully",
        "data": system
    }



@router.get("/user/{user_id}")
def get_user_solar_system(user_id: int, db: Session = Depends(get_db)):

    system = db.query(UserSolarSystem)\
        .filter(UserSolarSystem.user_id == user_id)\
        .order_by(UserSolarSystem.id.desc())\
        .first()

    if not system:
        return {
            "message": "No solar system found",
            "data": None
        }

    return {
        "message": "Latest solar system fetched successfully",
        "data": {
            "system_size_kw": system.system_size_kw,
            "panel_type": system.panel_type,
            "inverter_type": system.inverter_type,
            "has_battery": system.has_battery,
            "battery_capacity": system.battery_capacity
        }
    }


@router.put("/update/{user_id}")
def update_user_solar_system(
    user_id: int,
    data: dict,
    db: Session = Depends(get_db)
):

    # latest user solar system
    system = db.query(UserSolarSystem)\
        .filter(UserSolarSystem.user_id == user_id)\
        .order_by(UserSolarSystem.id.desc())\
        .first()

    if not system:
        raise HTTPException(
            status_code=404,
            detail="No solar system found"
        )

    # update fields
    system.system_size_kw = data.get("system_size_kw")
    system.panel_type = data.get("panel_type")
    system.inverter_type = data.get("inverter_type")
    system.has_battery = data.get("has_battery")
    system.battery_capacity = data.get("battery_capacity")

    db.commit()
    db.refresh(system)

    return {
        "message": "Solar system updated successfully",
        "data": {
            "system_size_kw": system.system_size_kw,
            "panel_type": system.panel_type,
            "inverter_type": system.inverter_type,
            "has_battery": system.has_battery,
            "battery_capacity": system.battery_capacity
        }
    }