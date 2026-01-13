from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import VehicleCreate, VehicleRead
from ..services import park_vehicle, exit_vehicle
from ..exceptions import(
    VehicleAlreadyParked,
    NoAvailableSlot,
    VehicleNotFound
)

router = APIRouter(
    prefix="/parking",
    tags=["Parking"]
)

@router.post(
    "/park",
    response_model=VehicleRead,
    status_code=status.HTTP_201_CREATED
)
def park_vehicle_route(
    vehicle_in : VehicleCreate,
    db: Session = Depends(get_db)
): 
    try:
        return park_vehicle(db, vehicle_in)
    
    except VehicleAlreadyParked:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vehicle is already parked"
        )
    except NoAvailableSlot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No available parking slot"
        )
    
@router.put(
    "/exit/{plate_number}",
    response_model=VehicleRead
)
def exit_vehicle_route(
    plate_number: str,
    db: Session = Depends(get_db)
):
    try:
        return exit_vehicle(db, plate_number)
    
    except VehicleNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Vehicle npt found or already exited"
        )