# # # app/models/user_solar_system.py

# # from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey
# # from sqlalchemy.orm import relationship
# # from app.database import Base

# # class UserSolarSystem(Base):
# #     __tablename__ = "user_solar_systems"

# #     id = Column(Integer, primary_key=True, index=True)

# #     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

# #     system_size_kw = Column(Float, nullable=False)
# #     number_of_panels = Column(Integer, nullable=False)
# #     panel_type = Column(String, default="monocrystalline")
# #     per_panel_watt = Column(Integer, default=550)

# #     inverter_type = Column(String, nullable=False)  # ongrid / offgrid / hybrid
# #     has_battery = Column(Boolean, default=False)
# #     battery_capacity = Column(Float, nullable=True)

# #     user = relationship("User", back_populates="solar_system")
    
# from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey
# from sqlalchemy.orm import relationship
# from app.database import Base

# class UserSolarSystem(Base):
#     __tablename__ = "user_solar_systems"

#     id = Column(Integer, primary_key=True, index=True)

#     user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

#     system_size_kw = Column(Float, nullable=False)
#     number_of_panels = Column(Integer, nullable=False)
#     panel_type = Column(String, default="monocrystalline")
#     per_panel_watt = Column(Integer, default=550)

#     inverter_type = Column(String, nullable=False)
#     has_battery = Column(Boolean, default=False)
#     battery_capacity = Column(Float, nullable=True)

#     # user = relationship("User", back_populates="solar_system")
#     user = relationship("User", back_populates="user_solar_system")



#     # file name models/user_solar_system

from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class UserSolarSystem(Base):
    __tablename__ = "user_solar_systems"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    system_size_kw = Column(Float, nullable=False)
    number_of_panels = Column(Integer, nullable=False)
    panel_type = Column(String, default="monocrystalline")
    per_panel_watt = Column(Integer, default=550)

    inverter_type = Column(String, nullable=False)
    has_battery = Column(Boolean, default=False)
    battery_capacity = Column(Float, nullable=True)

    user = relationship("User", back_populates="user_solar_system")