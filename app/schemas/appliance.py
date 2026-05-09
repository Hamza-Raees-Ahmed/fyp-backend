from pydantic import BaseModel

class ApplianceCreate(BaseModel):
    appliance_name: str
    usage_hours: int
    quantity: int
    power_rating: int
    user_id: int


class ApplianceResponse(BaseModel):
    id: int
    appliance_name: str
    usage_hours: int
    quantity: int
    power_rating: int

    class Config:
        from_attributes = True

        from pydantic import BaseModel

class ApplianceUpdate(BaseModel):
    appliance_name: str
    quantity: int
    power_rating: float
    daily_hours: float