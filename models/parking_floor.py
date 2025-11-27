from models.parking_spot import ParkingSpot


class ParkingFloor:

    def __init__(self, floor_id: int):
        self.floor_id = floor_id
        self.spots = []

    def add_spot(self, spot: ParkingSpot):
        self.spots.append(spot)

    def get_available_spots(self):
        return [s for s in self.spots if not s.is_occupied]

    def __repr__(self):
        return f"Floor {self.floor_id} - Spots: {len(self.spots)}"
