# from math import ceil
# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session

# from app.database import get_db
# from app.models.solar import SolarEstimate
# from app.models.user import User

# router = APIRouter(prefix="/solar", tags=["Solar"])


# @router.post("/estimate")
# def estimate(data: dict, db: Session = Depends(get_db)):

#     # ---------------- INPUT ----------------
#     user_id = data.get("user_id")
#     monthly_units = data.get("monthly_units", 0)
#     roof_area = data.get("roof_area", None)
#     orientation = data.get("orientation", "south").lower()

#     # 🔥 CHECK USER
#     user = db.query(User).filter(User.id == user_id).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     # ---------------- KARACHI CONFIG ----------------
#     sunlight_hours = 5.7
#     panel_size_kw = 0.55
#     electricity_rate = 55
#     cost_per_kw = 140000
#     efficiency_factor = 0.80
#     oversize_factor = 1.25
#     saving_efficiency = 0.75

#     # ---------------- ORIENTATION ----------------
#     orientation_map = {
#         "south": 1.0,
#         "east": 0.9,
#         "west": 0.9,
#         "north": 0.75
#     }

#     orientation_factor = orientation_map.get(orientation, 1.0)

#     # ---------------- CALCULATIONS ----------------

#     daily_units = monthly_units / 30

#     system_size_kw = (daily_units / sunlight_hours) * oversize_factor

#     system_size_kw = system_size_kw / (efficiency_factor * orientation_factor)

#     panels = ceil(system_size_kw / panel_size_kw)

#     # ---------------- ROOF LIMIT ----------------
#     if roof_area:
#         panel_area = 2
#         max_panels = int(roof_area / panel_area)
#         panels = min(panels, max_panels)

#     # ---------------- OUTPUT ----------------

#     monthly_output = system_size_kw * sunlight_hours * 30 * efficiency_factor

#     savings = monthly_units * electricity_rate * saving_efficiency

#     installation_cost = system_size_kw * cost_per_kw

#     payback_years = installation_cost / (savings * 12) if savings > 0 else 0

#     per_panel_monthly = panel_size_kw * sunlight_hours * 30 * efficiency_factor

#     # ---------------- SAVE TO DB ----------------
#     new_estimate = SolarEstimate(
#         monthly_units=monthly_units,
#         system_size_kw=system_size_kw,
#         panels=panels,
#         monthly_output=monthly_output,
#         savings=savings,
#         installation_cost=installation_cost,
#         payback_years=payback_years,
#         user_id=user_id   # 🔥 relation
#     )

#     db.add(new_estimate)
#     db.commit()
#     db.refresh(new_estimate)

#     # ---------------- RESPONSE ----------------
#     return {
#         "id": new_estimate.id,
#         "user_id": user_id,
#         "recommended_panels": panels,
#         "system_size_kw": round(system_size_kw, 2),
#         "monthly_output_kwh": round(monthly_output),
#         "per_panel_monthly_kwh": round(per_panel_monthly),
#         "monthly_savings_pkr": round(savings),
#         "installation_cost_pkr": round(installation_cost),
#         "payback_years": round(payback_years, 1)
#     }



# @router.get("/user/{user_id}")
# def get_user_estimates(user_id: int, db: Session = Depends(get_db)):

#     estimates = db.query(SolarEstimate).filter(SolarEstimate.user_id == user_id).all()

#     return estimates








# @router.post("/solar/system")
# def create_solar_system(data: dict, db: Session = Depends(get_db)):

#     result = calculate_solar(
#         system_kw=data["system_kw"],
#         panel_watt=data["panel_watt"]
#     )

#     solar = SolarSystem(
#         user_id=data["user_id"],
#         system_kw=data["system_kw"],
#         panel_type=data["panel_type"],
#         panel_watt=data["panel_watt"],
#         panel_area_sqm=data["panel_area_sqm"],
#         inverter_type=data["inverter_type"],

#         panel_count=result["panel_count"],
#         daily_kwh=result["daily_kwh"],
#         monthly_kwh=result["monthly_kwh"]
#     )

#     db.add(solar)
#     db.commit()
#     db.refresh(solar)

#     return {
#         "message": "Solar system saved successfully",
#         "result": solar
#     }
from math import ceil
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.solar import SolarEstimate
# from app.models.solar_system import SolarSystem
from app.models.user_solar_system import UserSolarSystem
from app.models.user import User
from app.utils import calculate_solar

router = APIRouter(prefix="/solar", tags=["Solar"])


# ---------------- SOLAR ESTIMATE ----------------
# @router.post("/estimate")
# def estimate(data: dict, db: Session = Depends(get_db)):

#     user_id = data.get("user_id")
#     monthly_units = data.get("monthly_units", 0)
#     roof_area = data.get("roof_area", None)
#     orientation = data.get("orientation", "south").lower()

#     # 🔥 CHECK USER
#     user = db.query(User).filter(User.id == user_id).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     # ---------------- CONFIG ----------------
#     sunlight_hours = 5.7
#     panel_size_kw = 0.55
#     electricity_rate = 55
#     cost_per_kw = 140000
#     efficiency_factor = 0.80
#     oversize_factor = 1.25
#     saving_efficiency = 0.75

#     orientation_map = {
#         "south": 1.0,
#         "east": 0.9,
#         "west": 0.9,
#         "north": 0.75
#     }

#     orientation_factor = orientation_map.get(orientation, 1.0)

#     # ---------------- CALCULATIONS ----------------
#     daily_units = monthly_units / 30

#     system_size_kw = (daily_units / sunlight_hours) * oversize_factor
#     system_size_kw = system_size_kw / (efficiency_factor * orientation_factor)

#     panels = ceil(system_size_kw / panel_size_kw)

#     if roof_area:
#         panel_area = 2
#         max_panels = int(roof_area / panel_area)
#         panels = min(panels, max_panels)

#     monthly_output = system_size_kw * sunlight_hours * 30 * efficiency_factor
#     savings = monthly_units * electricity_rate * saving_efficiency
#     installation_cost = system_size_kw * cost_per_kw
#     payback_years = installation_cost / (savings * 12) if savings > 0 else 0

#     per_panel_monthly = panel_size_kw * sunlight_hours * 30 * efficiency_factor

#     # ---------------- SAVE ----------------
#     new_estimate = SolarEstimate(
#         monthly_units=monthly_units,
#         system_size_kw=system_size_kw,
#         panels=panels,
#         monthly_output=monthly_output,
#         savings=savings,
#         installation_cost=installation_cost,
#         payback_years=payback_years,
#         user_id=user_id
#     )

#     db.add(new_estimate)
#     db.commit()
#     db.refresh(new_estimate)

#     return {
#         "id": new_estimate.id,
#         "user_id": user_id,
#         "recommended_panels": panels,
#         "system_size_kw": round(system_size_kw, 2),
#         "monthly_output_kwh": round(monthly_output),
#         "per_panel_monthly_kwh": round(per_panel_monthly),
#         "monthly_savings_pkr": round(savings),
#         "installation_cost_pkr": round(installation_cost),
#         "payback_years": round(payback_years, 1)
#     }

@router.post("/estimate")
def estimate(data: dict, db: Session = Depends(get_db)):

    # ---------------- INPUT ----------------
    user_id = data.get("user_id")
    monthly_units = data.get("monthly_units", 0)   #  user enters units (kWh)
    roof_area = data.get("roof_area", None)
    orientation = data.get("orientation", "south").lower()

    if monthly_units <= 0:
        raise HTTPException(status_code=400, detail="Monthly units required")

    # 🔥 CHECK USER
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # ---------------- KARACHI CONFIG ----------------
    sunlight_hours = 5.7              # avg Karachi sun hours
    panel_size_kw = 0.55              # 550W panel
    electricity_rate = 55             # PKR per unit
    cost_per_kw = 140000              # installation cost
    efficiency_factor = 0.80          # losses
    oversize_factor = 1.25            # system oversizing
    saving_efficiency = 0.75          # realistic savings

    orientation_map = {
        "south": 1.0,
        "east": 0.9,
        "west": 0.9,
        "north": 0.75
    }

    orientation_factor = orientation_map.get(orientation, 1.0)

    # ---------------- CALCULATIONS ----------------

    # daily consumption
    daily_units = monthly_units / 30

    # required system size (kW)
    system_size_kw = (daily_units / sunlight_hours)
    system_size_kw *= oversize_factor
    system_size_kw /= (efficiency_factor * orientation_factor)

    # panels required
    panels = ceil(system_size_kw / panel_size_kw)

    # roof constraint (optional)
    if roof_area:
        panel_area = 2   # m² per panel
        max_panels = int(roof_area / panel_area)
        panels = min(panels, max_panels)

    # actual system size after panel adjustment
    system_size_kw = panels * panel_size_kw

    # energy production
    monthly_output = system_size_kw * sunlight_hours * 30 * efficiency_factor
    daily_output = monthly_output / 30

    # savings (based on user's bill)
    savings = monthly_units * electricity_rate * saving_efficiency

    # installation cost
    installation_cost = system_size_kw * cost_per_kw

    # ROI (years)
    payback_years = installation_cost / (savings * 12) if savings > 0 else 0

    per_panel_monthly = panel_size_kw * sunlight_hours * 30 * efficiency_factor

    # ---------------- SAVE ----------------
    new_estimate = SolarEstimate(
        user_id=user_id,
        monthly_units=monthly_units,
        system_size_kw=system_size_kw,
        panels=panels,
        monthly_output=monthly_output,
        daily_output=daily_output,
        savings=savings,
        installation_cost=installation_cost,
        payback_years=payback_years,
        orientation=orientation
    )

    db.add(new_estimate)
    db.commit()
    db.refresh(new_estimate)

    # ---------------- RESPONSE ----------------
    return {
        "id": new_estimate.id,
        "user_id": user_id,
        "recommended_panels": panels,
        "system_size_kw": round(system_size_kw, 2),
        "daily_output_kwh": round(daily_output, 2),
        "monthly_output_kwh": round(monthly_output),
        "per_panel_monthly_kwh": round(per_panel_monthly),
        "monthly_savings_pkr": round(savings),
        "installation_cost_pkr": round(installation_cost),
        "payback_years": round(payback_years, 1)
    }



@router.get("/solar-estimate/{user_id}")
def get_estimate(user_id: int, db: Session = Depends(get_db)):
    estimate = db.query(SolarEstimate).filter(
        SolarEstimate.user_id == user_id
    ).order_by(SolarEstimate.id.desc()).first()

    if not estimate:
        return {"detail": "Not found"}

    return estimate













# ---------------- GET USER ESTIMATES ----------------
# @router.get("/user/{user_id}")
# def get_user_estimates(user_id: int, db: Session = Depends(get_db)):
#     return db.query(SolarEstimate).filter(SolarEstimate.user_id == user_id).all()

@router.get("/user/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    return {
        "id": user.id,
        "username": user.username
    }



# ---------------- SOLAR SYSTEM CREATE ----------------
# @router.post("/solar/system-detail")
def create_solar_system(data: dict, db: Session = Depends(get_db)):

    result = calculate_solar(
        system_kw=data["system_kw"],
        panel_watt=data["panel_power_w"]   # ✅ FIXED
    )

    solar = SolarSystem(
        user_id=data["user_id"],

        # 🔹 INPUT FIELDS (MATCH MODEL)
        system_size_kw=data["system_kw"],
        panel_type=data["panel_type"],
        panel_power_w=data["panel_power_w"],

        # 🔹 CALCULATED FIELDS (MATCH MODEL)
        total_panels=result["panel_count"],
        per_panel_daily=result["daily_kwh"],
        per_panel_monthly=result["monthly_kwh"],
        total_daily_output=result["daily_kwh"],
        total_monthly_output=result["monthly_kwh"]
    )

    db.add(solar)
    db.commit()
    db.refresh(solar)

    return {
        "message": "Solar system saved successfully",
        "result": solar
    }

  
