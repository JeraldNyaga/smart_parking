# This will be in the Schemas
from enum import StrEnum
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime
import re

class SlotSize(StrEnum):
    small = "small"
    medium = "medium"
    large = "large"

class VehicleType(StrEnum):
    bike = "bike"
    car = "car"
    truck = "truck"

class ParkingSlotCreate(BaseModel):
    slot_number: str = Field(..., pattern=r"^[A-Z]-\d{2}$")
    size: SlotSize

    @field_validator("slot_number")
    @classmethod
    def uppercase_slot_number(cls, v):
        if not re.match(r"^[A-Z]-\d{2}$", v):
            raise ValueError("slot_number must match format A-01, B-02 e.t.c")
        
        return v
    
class VehicleCreate(BaseModel):
    plate_number : str = Field(..., pattern=r"^[A-Z0-9\-]+$")
    vehicle_type: VehicleType
    

    @field_validator("plate_number")
    @classmethod
    def parse_plate_uppercase(cls, v):
        if v != v.upper():
            raise ValueError("plate_number must be uppercase")
        
        return v
    

class ParkingSlotRead(BaseModel):
    id: int
    slot_number: str
    size: SlotSize
    is_occupied: bool

    model_config = ConfigDict(from_attributes=True, use_enum_values=False)

class VehicleRead(BaseModel):
    id: int
    plate_number: str
    vehicle_type: VehicleType
    entry_time: datetime
    exit_time: datetime | None
    slot: ParkingSlotRead

    model_config = ConfigDict(from_attributes=True, use_enum_values=False)