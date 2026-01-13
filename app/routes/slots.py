from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import ParkingSlotCreate, ParkingSlotRead
from ..services import(
    create_parking_slot,
    list_parking_slots,
    delete_parking_slot
)

from ..exceptions import SlotAlreadyExists, SlotOccupied

router = APIRouter(
    prefix="/slots",
    tags=["Parking Slots"]
)

@router.post(
    "",
    response_model=ParkingSlotRead,
    status_code=status.HTTP_201_CREATED
)

def create_slot_route(
    slot_in: ParkingSlotCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_parking_slot(db, slot_in)
    
    except SlotAlreadyExists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Parking slot already exists"
        )
    
@router.get(
    "",
    response_model=list[ParkingSlotRead]
)

def list_slots_route(
    available: bool | None = None,
    size: str | None = None,
    db: Session = Depends(get_db)
):
    return list_parking_slots(db, available=available, size=size)

@router.delete(
    "/{slot_number}",
    status_code=status.HTTP_204_NO_CONTENT
)

def delete_slot_route(
    slot_number: str,
    db: Session =  Depends(get_db)
):
    try:
        delete_parking_slot(db, slot_number)

    except SlotOccupied:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete an occupied slot"
        )

