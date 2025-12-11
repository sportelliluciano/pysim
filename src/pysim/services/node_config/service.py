import threading

from pysim.models.interface import InterfaceMode


class NodeConfigService:
    """
    Configuration provider for the `Node` controller.

    This service manages the network at the `Node` level, by assigning each
    Node container a simulation node.
    """

    def __init__(self, network):
        self.network = network
        self.nodes_left = list(
            node_id for node_id in self.network.node_ids() if node_id != "root"
        )
        # Root's container ID is unimportant, it's a separate service
        self.assignments = {"root": "root"}  # Container ID -> Node ID
        self.lock = threading.Lock()

    def get_container_config(self, container_id):
        """
        Attaches the container to a specific node in the simulation and returns
        its configuration. This method is idempotent, the same container id will
        always return the same configuration.

        Each new container ID will consume a node from the simulation. Once all
        the nodes have been consumed, new container IDs will not be assigned and
        this method will return `None` instead.
        """
        if node_id := self._find_or_attach_node(container_id):
            node = self.network.get_node(node_id)
            return {
                "name": node_id,
                "connect_order": [str(co) for co in node.connect_order],
                "connect_delay": node.connect_delay,
                "links": {
                    str(o): f"{link.destination[0]}.{link.destination[1]}"
                    for o, link in node.links.items()
                    if link.mode == InterfaceMode.Station
                },
            }

        return None

    def _find_or_attach_node(self, container_id):
        """
        Returns the simulation node ID attached to the container.

        Will create a new assignment if the container ID is not assigned to
        any node yet.
        """
        with self.lock:
            if node_id := self.assignments.get(container_id):
                return node_id

            if not self.nodes_left:
                return None

            assigned_node_id = self.nodes_left.pop()
            node = self.network.get_node(assigned_node_id)
            node.container_id = container_id
            self.assignments[container_id] = assigned_node_id

        return assigned_node_id
