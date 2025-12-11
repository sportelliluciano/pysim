import enum
from dataclasses import dataclass

from .orientation import Orientation


class InterfaceMode(enum.Enum):
    Station = "sta"
    Ap = "ap"

    def __str__(self):
        return self.value


@dataclass
class Interface:
    destination: (str, Orientation)
    mode: InterfaceMode

    def json(self):
        return {
            "destination": f"{self.destination[0]}.{self.destination[1]}",
            "mode": str(self.mode),
        }
