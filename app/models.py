# ParkingSlot
# Vehicle

from database import Base
from sqlalchemy import String, Integer, Boolean, Column, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from enum import StrEnum

# This will be in the Schemas
class SlotSize(StrEnum):
    small = "small"
    medium = "medium"
    large = "large"

class VehicleType(StrEnum):
    bike = "bike"
    car = "car"
    truck = "truck"


class ParkingSlot(Base):
    __tablename__ = 'parking_slots'

    id = Column(Integer, primary_key=True, index=True)
    slot_number = Column(String, unique=True, nullable=False) # Has a format of A-01, B-12
    size = Column(String, nullable=False) # enum smallm medium and large
    is_occupied = Column(Boolean, default=False, nullable=False)

    # The relationship
    vehicles = relationship("Vehicle", back_populates="slot")


class Vehicle(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, index=True)
    plate_number = Column(String, unique=True) #uppercase, regex validated
    vehicle_type = Column(String) #enum bike, car, truck
    entry_time = Column(DateTime(timezone=True), server_default=func.now())
    exit_time = Column(DateTime(timezone=True), nullable=True)

    slot_id = Column(Integer, ForeignKey("parking_slots.id"))

    #relationships
    slot = relationship("ParkingSlot", back_populates="vehicles")
