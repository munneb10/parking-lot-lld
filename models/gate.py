from .gate_type import GateType

class Gate:

    def __init__(self, gate_id: int, gate_type: GateType):
        self.gate_id = gate_id
        self.gate_type = gate_type
