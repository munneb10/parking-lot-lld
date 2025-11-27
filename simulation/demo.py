from models.gate import Gate
from models.gate_type import GateType
from models.vehicle import Vehicle
from models.vehicle_type import VehicleType
from models.parking_spot import ParkingSpot
from models.parking_spot_type import ParkingSpotType
from models.parking_floor import ParkingFloor
from core.parking_lot import ParkingLot
from core.strategies.nearest_strategy import NearestSpotStrategy
from core.pricing.hourly_pricing import HourlyPricingStrategy
import time

floor1 = ParkingFloor(1)
floor1.add_spot(ParkingSpot(1, ParkingSpotType.SMALL))
floor1.add_spot(ParkingSpot(2, ParkingSpotType.MEDIUM))
floor1.add_spot(ParkingSpot(3, ParkingSpotType.LARGE))
floor1.add_spot(ParkingSpot(4, ParkingSpotType.ELECTRIC))

entry_gate = Gate(1, GateType.ENTRY)
exit_gate = Gate(2, GateType.EXIT)

lot = ParkingLot(
    assignment_strategy=NearestSpotStrategy(),
    pricing_strategy=HourlyPricingStrategy()
)

lot.add_floor(floor1)
lot.add_gate(entry_gate)
lot.add_gate(exit_gate)

v1 = Vehicle("ABC-123", VehicleType.CAR)
v2 = Vehicle("E-999", VehicleType.ELECTRIC)

ticket1 = lot.park_vehicle(v1, entry_gate)
print("Parked:", ticket1)

time.sleep(2)

ticket2 = lot.park_vehicle(v2, entry_gate)
print("Parked:", ticket2)

ticket, payment = lot.unpark_vehicle(ticket1.ticket_id, exit_gate)
print("\nUnparked:", ticket)
print("Payment:", payment.amount)
