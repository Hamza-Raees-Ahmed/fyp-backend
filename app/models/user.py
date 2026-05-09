# # from sqlalchemy import Column, Integer, String
# # from sqlalchemy.orm import relationship
# # from app.database import Base

# # class User(Base):
# #     __tablename__ = "users"

# #     id = Column(Integer, primary_key=True, index=True)
# #     username = Column(String)
# #     email = Column(String, unique=True)
# #     password = Column(String)

# #     # ✅ FIX RELATION
# #     solar_estimates = relationship("SolarEstimate", back_populates="user")
# from sqlalchemy import Column, Integer, String
# from sqlalchemy.orm import relationship
# from app.database import Base

# class User(Base):
#     __tablename__ = "users"

#     id = Column(Integer, primary_key=True, index=True)
#     username = Column(String)
#     email = Column(String, unique=True, index=True)
#     password = Column(String)

#     # 🔥 RELATION
    
#     solar_estimates = relationship("SolarEstimate", back_populates="user")
#     # solar_systems = relationship("SolarSystem", back_populates="user")
#     # app/models/user.py

# #     # solar_system = relationship("UserSolarSystem", back_populates="user", uselist=False)
# #     solar_system = relationship(
# #     "UserSolarSystem",
# #     back_populates="user",
# #     uselist=False   # 👈 ek hi system hoga
# # )


# from sqlalchemy.orm import relationship

# # solar_system = relationship("UserSolarSystem", back_populates="user")
# solar_system = relationship("SolarSystem", back_populates="user")
# print("USER MODEL ACTIVE")
    


# # filename model/user.py

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    # relations
    solar_estimates = relationship("SolarEstimate", back_populates="user")

    user_solar_system = relationship(
        "UserSolarSystem",
        back_populates="user",
        uselist=False
    )