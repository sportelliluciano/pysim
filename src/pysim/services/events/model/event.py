import dataclasses


@dataclasses.dataclass
class Event:
    timestamp: int
    source: str
    stream: str
    data: dict

    def __init__(self, timestamp: int, source: str, stream: str, data: dict):
        self.timestamp = timestamp
        self.source = source
        self.stream = stream
        self.data = data

    
    def json(self):
        return dataclasses.asdict(self)
