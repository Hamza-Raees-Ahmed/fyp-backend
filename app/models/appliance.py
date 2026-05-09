# from sqlalchemy import Column, Integer, Float, String, ForeignKey
# from sqlalchemy.orm import relationship
# from app.database import Base


# class Appliance(Base):
#     __tablename__ = "appliances"

#     id = Column(Integer, primary_key=True, index=True)

#     name = Column(String)
#     quantity = Column(Integer)
#     power_watts = Column(Float)
#     usage_hours = Column(Float)

#     daily_consumption_kwh = Column(Float)

#     # estimate_id = Column(Integer, ForeignKey("solar_estimates.id"))

#     # estimate = relationship("SolarEstimate", back_populates="appliances")

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Appliance(Base):
    __tablename__ = "appliances"

    id = Column(Integer, primary_key=True, index=True)
    appliance_name = Column(String)
    usage_hours = Column(Integer)
    quantity = Column(Integer)
    power_rating = Column(Integer)

    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User")