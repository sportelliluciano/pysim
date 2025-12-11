import os

from pysim.models.network import Network


class Config:
    def __init__(
        self,
        network: str | dict,
        connect_order: dict | None = None,
        connect_delay=5,
        networks_dir=None,
    ):
        self.network = self._parse_network(network, networks_dir or os.getcwd())
        self._parse_connect_order(self.network, connect_order or {}, connect_delay)
        self.connect_delay = connect_delay

    @staticmethod
    def _parse_network(network: str | dict, networks_dir) -> Network:
        if isinstance(network, str):
            return Network.load_from_config(
                os.path.join(networks_dir, f"{network}.json")
            )

        return Network.load_from_dict(network)

    @staticmethod
    def _parse_connect_order(network, connect_order, connect_delay):
        for node_id in connect_order:
            node = network.get_node(node_id)
            node.set_connect_order(connect_order[node_id], connect_delay)
