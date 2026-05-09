# from sqlalchemy import Column, Integer, Float, String, Boolean, ForeignKey
# from sqlalchemy.orm import relationship
# from app.database import Base


# class SolarEstimate(Base):
#     __tablename__ = "solar_estimates"

#     id = Column(Integer, primary_key=True, index=True)

#     # 👇 USER RELATION
#     user_id = Column(Integer, ForeignKey("users.id"))
#     user = relationship("User", back_populates="solar_estimates")

#     # ---------- INPUTS ----------
#     system_size_kw = Column(Float)
#     panel_type = Column(String)
#     area_per_panel = Column(Float)
#     power_per_panel_w = Column(Float)
#     inverter_type = Column(String)
#     battery_enabled = Column(Boolean, default=False)
#     battery_capacity_kwh = Column(Float, nullable=True)

#     # ---------- OUTPUTS ----------
#     total_panels = Column(Integer)
#     daily_energy_kwh = Column(Float)
#     monthly_energy_kwh = Column(Float)
#     savings_pkr = Column(Float)
from sqlalchemy import Column, Integer, Float,String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

# class SolarEstimate(Base):
#     __tablename__ = "solar_estimates"

#     id = Column(Integer, primary_key=True, index=True)

#     monthly_units = Column(Integer)
#     system_size_kw = Column(Float)
#     panels = Column(Integer)
#     monthly_output = Column(Float)
#     savings = Column(Float)
#     installation_cost = Column(Float)
#     payback_years = Column(Float)

#     # 🔥 FOREIGN KEY
#     user_id = Column(Integer, ForeignKey("users.id"))

#     # 🔥 RELATION
#     user = relationship("User", back_populates="estimates")

class SolarEstimate(Base):
    __tablename__ = "solar_estimates"

    id = Column(Integer, primary_key=True, index=True)

    # 🔹 USER INPUT
    monthly_units = Column(Integer)
    orientation = Column(String, default="south")

    # 🔹 SYSTEM DETAILS
    system_size_kw = Column(Float)
    panels = Column(Integer)

    total_daily_kwh = Column(Float)
    total_monthly_kwh = Column(Float)

    # 🔹 ENERGY OUTPUT
    daily_output = Column(Float)        # 🔥 NEW (API me use ho raha hai)
    monthly_output = Column(Float)



    # 🔹 FINANCIALS
    savings = Column(Float)
    installation_cost = Column(Float)
    payback_years = Column(Float)

    # 🔹 RELATION
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User", back_populates="solar_estimates")
    # appliances = relationship("Appliance", back_populates="estimate")