from .base_strategy import SpotAssignmentStrategy
from models.parking_spot_type import ParkingSpotType
from models.vehicle_type import VehicleType

class NearestSpotStrategy(SpotAssignmentStrategy):

    def find_spot(self, floors, vehicle):
        for floor in floors:
            for spot in floor.get_available_spots():
                if self._matches(vehicle, spot):
                    return floor, spot
        return None, None

    def _matches(self, vehicle, spot):
        if vehicle.vtype == VehicleType.BIKE:
            return spot.spot_type in [ParkingSpotType.SMALL, ParkingSpotType.MEDIUM]
        if vehicle.vtype == VehicleType.CAR:
            return spot.spot_type in [ParkingSpotType.MEDIUM, ParkingSpotType.LARGE]
        if vehicle.vtype == VehicleType.TRUCK:
            return spot.spot_type == ParkingSpotType.LARGE
        if vehicle.vtype == VehicleType.ELECTRIC:
            return spot.spot_type == ParkingSpotType.ELECTRIC

        return False
