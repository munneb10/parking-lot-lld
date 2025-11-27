import asyncio
import random
import time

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


# ---------- Shared parking lot (thread-safe) ----------

floor = ParkingFloor(1)
for i in range(1, 6):
    floor.add_spot(ParkingSpot(i, ParkingSpotType.MEDIUM))

entry_gate_1 = Gate(1, GateType.ENTRY)
entry_gate_2 = Gate(2, GateType.ENTRY)
exit_gate_1 = Gate(3, GateType.EXIT)
exit_gate_2 = Gate(4, GateType.EXIT)

lot = ParkingLot(
    assignment_strategy=NearestSpotStrategy(),
    pricing_strategy=HourlyPricingStrategy()
)

lot.add_floor(floor)
lot.add_gate(entry_gate_1)
lot.add_gate(entry_gate_2)
lot.add_gate(exit_gate_1)
lot.add_gate(exit_gate_2)

entry_selector = RoundRobinGateSelector(lot.gates, GateType.ENTRY)
exit_selector = RoundRobinGateSelector(lot.gates, GateType.EXIT)


async def async_car_lifecycle(plate: str):
    vehicle = Vehicle(plate, VehicleType.CAR)

    async def sync_work():
        # This inner function will be executed in a thread
        entry_gate = entry_selector.next_gate()
        try:
            ticket = lot.park_vehicle(vehicle, entry_gate)
            print(f"[ASYNC ENTER] {plate} via Gate {entry_gate.gate_id} -> "
                  f"Floor {ticket.floor.floor_id}, Spot {ticket.spot.spot_id}")

            # simulate parking duration
            time.sleep(random.uniform(0.3, 1.0))

            exit_gate = exit_selector.next_gate()
            ticket, payment = lot.unpark_vehicle(ticket.ticket_id, exit_gate)
            print(f"[ASYNC EXIT ] {plate} via Gate {exit_gate.gate_id} -> "
                  f"Paid {payment.amount:.2f}")
        except ParkingException as e:
            print(f"[ASYNC FAIL ] {plate}: {e}")

    # Run the blocking logic in a thread, but manage tasks with asyncio
    await asyncio.to_thread(sync_work)


async def main():
    num_cars = 15
    tasks = []

    print("\n--- Asyncio-based Simulation (15 cars, executed via thread pool) ---\n")

    for i in range(num_cars):
        plate = f"A-CAR-{i:02d}"
        tasks.append(asyncio.create_task(async_car_lifecycle(plate)))
        await asyncio.sleep(random.uniform(0.01, 0.05))

    await asyncio.gather(*tasks)

    print("\n--- Asyncio simulation complete ---")


if __name__ == "__main__":
    asyncio.run(main())
