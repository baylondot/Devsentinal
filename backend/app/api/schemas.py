from pydantic import BaseModel, Field
from typing import Optional

class InventoryCreate(BaseModel):
    name: str = Field(min_length=2,max_length=100)
    category: str = Field(min_length=2,max_length=60)
    sku: str = Field(min_length=2,max_length=80)
    quantity: float = Field(ge=0)
    daily_sales: float = Field(default=0,ge=0)
    days_to_expiry: int = Field(ge=0)
    unit_cost: float = Field(default=0,ge=0)
    perishable: bool = True

class InventoryUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    sku: Optional[str] = None
    quantity: Optional[float] = Field(default=None,ge=0)
    daily_sales: Optional[float] = Field(default=None,ge=0)
    days_to_expiry: Optional[int] = Field(default=None,ge=0)
    unit_cost: Optional[float] = Field(default=None,ge=0)
    perishable: Optional[bool] = None

class ForecastRequest(BaseModel):
    sku: str = "DEMO"
    brand: str = "DEMO"
    promotion_next_day: float = 0
    lag_1: float = Field(ge=0)
    lag_7: float = Field(ge=0)
    rolling_mean_7: float = Field(ge=0)
    rolling_std_7: float = Field(default=0,ge=0)
    day_of_week: int = Field(ge=0,le=6)

class RiskRequest(ForecastRequest):
    quantity: float = Field(ge=0)
    days_to_expiry: int = Field(ge=0)
