import threading
import time
import random

from models.vehicle import Vehicle
from models.vehicle_type import VehicleType
from models.gate import Gate
from models.gate_type import GateType
from models.parking_spot import ParkingSpot
from models.parking_spot_type import ParkingSpotType
from models.parking_floor import ParkingFloor

from core.parking_lot import ParkingLot
from core.strategies.nearest_strategy import NearestSpotStrategy
from core.pricing.hourly_pricing import HourlyPricingStrategy
from core.errors import ParkingException
from core.gate_selector import RoundRobinGateSelector

# ---------- Setup parking lot ----------

floor1 = ParkingFloor(1)
for i in range(1, 6):
    floor1.add_spot(ParkingSpot(i, ParkingSpotType.MEDIUM))

floor2 = ParkingFloor(2)
for i in range(6, 11):
    floor2.add_spot(ParkingSpot(i, ParkingSpotType.MEDIUM))

# Multiple ENTRY and EXIT gates
entry_gate_1 = Gate(1, GateType.ENTRY)
entry_gate_2 = Gate(2, GateType.ENTRY)

exit_gate_1 = Gate(3, GateType.EXIT)
exit_gate_2 = Gate(4, GateType.EXIT)

lot = ParkingLot(
    assignment_strategy=NearestSpotStrategy(),
    pricing_strategy=HourlyPricingStrategy()
)

lot.add_floor(floor1)
lot.add_floor(floor2)
lot.add_gate(entry_gate_1)
lot.add_gate(entry_gate_2)
lot.add_gate(exit_gate_1)
lot.add_gate(exit_gate_2)

# Round-robin gate selectors (load balancing)
entry_selector = RoundRobinGateSelector(lot.gates, GateType.ENTRY)
exit_selector = RoundRobinGateSelector(lot.gates, GateType.EXIT)


# ---------- Car lifecycle in a thread ----------

def car_lifecycle(plate: str):
    vehicle = Vehicle(plate, VehicleType.CAR)
    entry_gate = entry_selector.next_gate()

    try:
        ticket = lot.park_vehicle(vehicle, entry_gate)
        print(f"[ENTER] {plate} via Gate {entry_gate.gate_id} -> "
              f"Floor {ticket.floor.floor_id}, Spot {ticket.spot.spot_id}")

        # stay parked for 0.5 to 2 seconds
        time.sleep(random.uniform(0.5, 2.0))

        exit_gate = exit_selector.next_gate()
        ticket, payment = lot.unpark_vehicle(ticket.ticket_id, exit_gate)

        print(f"[EXIT ] {plate} via Gate {exit_gate.gate_id} -> "
              f"Paid {payment.amount:.2f}")

    except ParkingException as e:
        print(f"[FAIL ] {plate} could not park: {e}")


# ---------- Run many cars concurrently ----------

def main():
    num_cars = 20
    threads = []

    print("\n--- Advanced Concurrency Simulation (20 cars, 2 floors, 2 entry + 2 exit gates) ---\n")

    for i in range(num_cars):
        plate = f"CAR-{i:02d}"
        t = threading.Thread(target=car_lifecycle, args=(plate,))
        threads.append(t)
        t.start()
        # Slight stagger to simulate near-concurrent arrivals
        time.sleep(random.uniform(0.01, 0.05))

    for t in threads:
        t.join()

    print("\n--- Simulation complete ---")


if __name__ == "__main__":
    main()
