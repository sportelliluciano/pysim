from .interface import Interface, InterfaceMode
from .orientation import Orientation


class Node:
    def __init__(self, node_id, links=None, position=None, name=None):
        self.name = name or node_id
        self.node_id = node_id
        self.connect_order = []
        self.connect_delay = 0
        self.links = self._parse_interfaces(node_id, links or {})
        self.position = self._parse_position(position)
        self.container_id = None

    def json(self):
        return {
            "name": self.name,
            "connectOrder": [str(co) for co in self.connect_order],
            "links": {str(o): link.json() for o, link in self.links.items()},
            "position": self.position,
            "containerId": self.container_id,
        }

    def __repr__(self):
        result = f"Node(node_id={self.node_id!r}, links={self.links!r}"
        if self.connect_order:
            result += f", connect_order={self.connect_order!r}"
        if self.position:
            result += f", position={self.position!r}"
        return result + ")"

    def set_connect_order(self, connect_order, connect_delay=5):
        if len(connect_order) == 1:
            raise ValueError(
                f"Invalid `connectOrder` for node {self.node_id!r}: at least 2 elements are required"
            )

        try:
            self.connect_order = [Orientation(o) for o in connect_order]
            self.connect_delay = connect_delay
        except ValueError as e:
            raise ValueError(
                f"Invalid `connectOrder` for node {self.node_id!r}: {e!r} is not a valid orientation"
            )

    @staticmethod
    def _parse_interfaces(node_id, node_links):
        result = {}

        try:
            for src_orientation in node_links:
                dst_node, dst_orientation = node_links[src_orientation].split(".")
                result[Orientation(src_orientation)] = Interface(
                    destination=(dst_node, Orientation(dst_orientation)),
                    mode=InterfaceMode.Station,
                )
        except ValueError as e:
            raise ValueError(f"Invalid `links` for node {node_id!r}: {e.args[0]}")

        return result

    @staticmethod
    def _parse_position(position):
        if not position:
            return None

        x, y = position
        return float(x), float(y)
