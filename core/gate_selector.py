import threading
from typing import List
from models.gate import Gate
from models.gate_type import GateType

class RoundRobinGateSelector:

    def __init__(self, gates: List[Gate], gate_type: GateType):
        self.gates = [g for g in gates if g.gate_type == gate_type]
        if not self.gates:
            raise ValueError(f"No gates of type {gate_type} found")

        self._index = 0
        self._lock = threading.Lock()

    def next_gate(self) -> Gate:
        with self._lock:
            gate = self.gates[self._index]
            self._index = (self._index + 1) % len(self.gates)
            return gate
