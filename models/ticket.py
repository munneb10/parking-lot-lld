from datetime import datetime
from utils.id_generator import generate_id

class Ticket:

    def __init__(self, vehicle, spot, floor, entry_gate):
        self.ticket_id = generate_id()
        self.vehicle = vehicle
        self.spot = spot
        self.floor = floor
        self.entry_time = datetime.now()
        self.exit_time = None
        self.entry_gate = entry_gate
        self.exit_gate = None
        self.amount = None

    def close(self, amount, exit_gate):
        self.exit_time = datetime.now()
        self.exit_gate = exit_gate
        self.amount = amount

    def get_exit_gate(self):
        if self.exit_gate:
            return self.exit_gate.gate_id
        else:
            return "NONE"
    def __repr__(self):
        return f"Ticket({self.ticket_id}, {self.vehicle}, Spot={self.spot.spot_id}, Floor={self.floor.floor_id}, Entry Gate={self.entry_gate.gate_id}, Exit Gate={self.get_exit_gate()})"
