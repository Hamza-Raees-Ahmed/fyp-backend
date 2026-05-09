from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.appliance import Appliance
from app.schemas.appliance import ApplianceCreate ,ApplianceUpdate

router = APIRouter(prefix="/appliance", tags=["Appliance"])

# Add  appliances
@router.post("/usage-pattern")
def add_appliance(data: list[ApplianceCreate], db: Session = Depends(get_db)):

    saved_data = []

    for item in data:
        new_appliance = Appliance(**item.dict())
        db.add(new_appliance)
        saved_data.append(new_appliance)

    db.commit()

    # refresh all
    for item in saved_data:
        db.refresh(item)

    return {
        "message": "All appliances added successfully",
        "data": saved_data
    }

@router.get("/usage-pattern/{user_id}")
def get_user_appliances(
    user_id: int,
    db: Session = Depends(get_db)
):

    appliances = db.query(Appliance)\
        .filter(Appliance.user_id == user_id)\
        .all()

    if not appliances:
        return {
            "message": "No appliances found",
            "data": []
        }

    return {
        "message": "Appliances fetched successfully",
        "data": appliances
    }



@router.delete("/delete/{appliance_id}")
def delete_appliance(
    appliance_id: int,
    db: Session = Depends(get_db)
):

    appliance = db.query(Appliance)\
        .filter(Appliance.id == appliance_id)\
        .first()

    if not appliance:
        raise HTTPException(
            status_code=404,
            detail="Appliance not found"
        )

    db.delete(appliance)
    db.commit()

    return {
        "message": "Appliance deleted successfully"
    }


@router.put("/update/{appliance_id}")
def update_appliance(
    appliance_id: int,
    data: ApplianceUpdate,
    db: Session = Depends(get_db)
):

    appliance = db.query(Appliance)\
        .filter(Appliance.id == appliance_id)\
        .first()

    if not appliance:
        raise HTTPException(
            status_code=404,
            detail="Appliance not found"
        )

    appliance.appliance_name = data.appliance_name
    appliance.quantity = data.quantity
    appliance.power_rating = data.power_rating

    # 🔥 FIXED LINE
    appliance.usage_hours = data.daily_hours

    db.commit()
    db.refresh(appliance)

    return {
        "message": "Appliance updated successfully",
        "data": appliance
    }