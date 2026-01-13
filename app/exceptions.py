class ParkingException(Exception):
    pass

class SlotAlreadyExists(ParkingException):
    pass

class NoAvailableSlot(ParkingException):
    pass

class VehicleAlreadyParked(ParkingException):
    pass

class SlotOccupied(ParkingException):
    pass

class VehicleNotFound(ParkingException):
    pass
