from sqlalchemy.orm import Session
from datetime import datetime, timezone

from .models import ParkingSlot, Vehicle
from .schemas import (
    ParkingSlotCreate,
    VehicleCreate
)

from .exceptions import(
    SlotAlreadyExists,
    NoAvailableSlot,
    VehicleAlreadyParked,
    SlotOccupied,
    VehicleNotFound
)

def create_parking_slot(
        db: Session,
        slot_in: ParkingSlotCreate
) -> ParkingSlot:
    exisiting_slot = (
        db.query(ParkingSlot)
        .filter(ParkingSlot.slot_number == slot_in.slot_number)
        .first()
    )

    if exisiting_slot:
        raise SlotAlreadyExists()
    
    slot = ParkingSlot(
        slot_number = slot_in.slot_number,
        size = slot_in.size,
        is_occupied = False
    )

    db.add(slot)
    db.commit()
    db.refresh(slot)

    return slot


def list_parking_slots(db: Session, available: bool | None = None, size:str | None= None):
    query = db.query(ParkingSlot)

    if available is not None:
        query = query.filter(ParkingSlot.is_occupied == (not available))
    
    if size:
        query = query.filter(ParkingSlot.size == size)

    return query.all()


def _vehicle_exists(db: Session, plate_number: str) -> bool:
    return(
        db.query(Vehicle)
        .filter(Vehicle.plate_number == plate_number)
        .first()
        is not None
    )

def _compatible_sizes(vehicle_type: str) -> list[str]:
    return{
        "bike" : ["small", "medium", "large"],
        "car" : ["medium", "large"],
        "truck" : ["large"]
    }[vehicle_type]

def park_vehicle(
        db: Session,
        vehicle_in: VehicleCreate
) -> Vehicle:
    if _vehicle_exists(db, vehicle_in.plate_number):
        raise VehicleAlreadyParked()
    
    compatible_sizes = _compatible_sizes(vehicle_in.vehicle_type)

    slot = (
        db.query(ParkingSlot)
        .filter(
            ParkingSlot.is_occupied == False,
            ParkingSlot.size.in_(compatible_sizes)
        )
        .order_by(ParkingSlot.size)
        .first()
    )

    if not slot:
        raise NoAvailableSlot()
    
    vehicle = Vehicle(
        plate_number = vehicle_in.plate_number,
        vehicle_type = vehicle_in.vehicle_type,
        slot_id=slot.id
    )

    slot.is_occupied = True

    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)

    return vehicle

def exit_vehicle(
        db: Session,
        plate_number: str
) -> Vehicle:
    vehicle = (
        db.query(Vehicle)
        .filter(Vehicle.plate_number == plate_number)
        .first()
    )    

    if not vehicle:
        raise VehicleNotFound()
    
    if vehicle.exit_time is not None:
        raise VehicleNotFound()
    
    vehicle.exit_time = datetime.now(timezone.utc)
    vehicle.slot.is_occupied = False

    db.commit()
    db.refresh(vehicle)

    return vehicle

def delete_parking_slot(
        db: Session,
        slot_number: str
):
    slot = (
        db.query(ParkingSlot)
        .filter(ParkingSlot.slot_number == slot_number)
        .first()
    )

    if not slot:
        raise VehicleNotFound()
    
    if slot.is_occupied:
        raise SlotOccupied()
    
    db.delete(slot)
    db.commit()