import threading
from core.errors import ParkingException
from models.ticket import Ticket
from models.payment import Payment

class ParkingLot:

    def __init__(self, assignment_strategy, pricing_strategy):
        self.floors = []
        self.gates = []
        self.assignment_strategy = assignment_strategy
        self.pricing_strategy = pricing_strategy
        self.active_tickets = {}
        self.lock = threading.Lock()

    def add_floor(self, floor):
        self.floors.append(floor)

    def add_gate(self, gate):
        self.gates.append(gate)

    def park_vehicle(self, vehicle, gate):
        with self.lock:
            if gate.gate_type.value != "ENTRY":
                raise ParkingException("Use an ENTRY gate to park")

            floor, spot = self.assignment_strategy.find_spot(self.floors, vehicle)
            if not spot:
                raise ParkingException("No available spot")

            spot.assign_vehicle(vehicle)
            ticket = Ticket(vehicle, spot, floor, gate)
            self.active_tickets[ticket.ticket_id] = ticket
            return ticket

    def unpark_vehicle(self, ticket_id, gate):
        with self.lock:
            if gate.gate_type.value != "EXIT":
                raise ParkingException("Use an EXIT gate to unpark")

            if ticket_id not in self.active_tickets:
                raise ParkingException("Invalid ticket ID")

            ticket = self.active_tickets[ticket_id]
            amount = self.pricing_strategy.calculate_amount(ticket)
            ticket.close(amount, gate)

            payment = Payment(ticket, amount)
            payment.pay()

            ticket.spot.free_spot()
            del self.active_tickets[ticket_id]

            return ticket, payment
