from .vehicle_type import VehicleType

class Vehicle:

    def __init__(self, license_plate: str, vtype: VehicleType):
        self.license_plate = license_plate
        self.vtype = vtype

    def __repr__(self):
        return f"{self.vtype.value}({self.license_plate})"
