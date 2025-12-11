from pysim.models.interface import InterfaceMode
from pysim.services.ui.model.grid import Grid


class UiService:
    """
    Provides support to the simulation UI.

    This service manages the network from a UI perspective. It gives each
    node a "physical" location to be plotted in a 2D graph and manages
    external links between nodes.
    """

    def __init__(self, network):
        self.network = network
        self.positions = self._place_nodes(network)

    def get_network(self):
        ui_network = {}
        for node_id in self.network.node_ids():
            node = self.network.get_node(node_id)
            x, y = self.positions[node_id]
            ui_network[node_id] = {
                "name": node.name,
                "containerId": node.container_id,
                "position": (x, y),
            }

        return {"nodes": ui_network, "externalLinks": self.network.link_map}

    @staticmethod
    def _place_nodes(network):
        grid = Grid()
        visited = set()
        queue = [("root", 0, 0)]

        while queue:
            node_id, ideal_x, ideal_y = queue.pop(0)
            if node_id in visited:
                continue

            visited.add(node_id)
            node = network.get_node(node_id)

            if fixed_position := node.position:
                ideal_x, ideal_y = fixed_position

            x, y = grid.find_free_spot(ideal_x, ideal_y)
            grid.add(node_id, x, y)

            for src_orientation, iface in node.links.items():
                if iface.mode == InterfaceMode.Ap:
                    # We could be parent of the peer, so add it to the queue
                    dst_node, dst_orientation = iface.destination
                    if dst_node not in visited:
                        queue.append(
                            (
                                dst_node,
                                x + dst_orientation.dx(),
                                y + dst_orientation.dy(),
                            )
                        )

        positions = {}
        for node_id, (x, y) in grid:
            if fixed_pos := network.get_node(node_id).position:
                if fixed_pos != (x, y):
                    print(f"WARN: node {node_id} moved from {fixed_pos} to {(x, y)}")

            positions[node_id] = (x, y)

        return positions
