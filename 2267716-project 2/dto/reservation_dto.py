from pydantic import BaseModel, Field
from typing import List, Literal
from datetime import datetime

VehicleClass = Literal["Economy", "Compact", "SUV"]
InsuranceTier = Literal["Basic", "Standard", "Premium"]
Addon = Literal["GPS", "ChildSeat", "ExtraDriver"]

class CreateReservationRequest(BaseModel):
    customerId: str = Field(min_length=1)
    locationId: str = Field(min_length=1)
    vehicleClass: VehicleClass
    pickupStart: datetime
    returnEnd: datetime
    addons: List[Addon] = []
    insuranceTier: InsuranceTier = "Basic"
    depositCents: int = Field(ge=0)

class CreateReservationResponse(BaseModel):
    reservationId: str
    status: str
