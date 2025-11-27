from .parking_spot_type import ParkingSpotType

class ParkingSpot:

    def __init__(self, spot_id: int, spot_type: ParkingSpotType):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.is_occupied = False
        self.vehicle = None

    def assign_vehicle(self, vehicle):
        if self.is_occupied:
            raise Exception("Spot already occupied")
        self.is_occupied = True
        self.vehicle = vehicle

    def free_spot(self):
        self.is_occupied = False
        self.vehicle = None

    def __repr__(self):
        occ = "X" if self.is_occupied else "O"
        return f"[{self.spot_type.value} Spot {self.spot_id} - {occ}]"
