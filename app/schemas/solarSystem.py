# # app/schemas/solar_system.py

# from pydantic import BaseModel
# from typing import Optional

# class SolarSystemCreate(BaseModel):
#     user_id: int
#     system_size_kw: float
#     number_of_panels: int
#     panel_type: str
#     per_panel_watt: int
#     inverter_type: str
#     has_battery: bool
#     battery_capacity: Optional[float] = None


# from pydantic import BaseModel
# from typing import Optional

# class SolarSystemCreate(BaseModel):
#     user_id: int
#     system_size_kw: float
#     number_of_panels: int
#     panel_type: str = "monocrystalline"
#     per_panel_watt: int = 550

#     inverter_type: str
#     has_battery: bool = False
#     battery_capacity: Optional[float] = None

#     class SolarSystemUpdate(BaseModel):
#     system_size_kw: float
#     panel_type: str
#     inverter_type: str
#     battery_capacity: float

from pydantic import BaseModel
from typing import Optional


class SolarSystemCreate(BaseModel):
    user_id: int
    system_size_kw: float
    number_of_panels: int
    panel_type: str = "monocrystalline"
    per_panel_watt: int = 550

    inverter_type: str
    has_battery: bool = False
    battery_capacity: Optional[float] = None


class SolarSystemUpdate(BaseModel):
    system_size_kw: float
    panel_type: str
    inverter_type: str
    battery_capacity: Optional[float] = None
    has_battery: bool = False