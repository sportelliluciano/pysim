import json

from pysim.models.interface import Interface, InterfaceMode
from pysim.models.node import Node


class Network:
    @staticmethod
    def load_from_config(config_file: str):
        with open(config_file) as f:
            network = json.load(f)
            return Network.load_from_dict(network)

    @staticmethod
    def load_from_dict(network):
        nodes = {
            node_id: Node(node_id, **node_config)
            for node_id, node_config in network.items()
        }
        root = nodes.get("root", Node("root"))
        assert root.links == {}, f"Invalid 'root' node: root is always AP"
        if not root.position:
            root.position = (0, 0)
        root.container_id = "root"

        nodes["root"] = root

        return Network(nodes)

    def __init__(self, nodes):
        self.nodes = nodes
        self.link_map = self._create_link_map(self.nodes)

    def json(self):
        return {
            "nodes": {node_id: node.json() for node_id, node in self.nodes.items()},
            "linkMap": self.link_map,
        }

    def node_ids(self):
        return self.nodes.keys()

    def get_node(self, node_id):
        return self.nodes[node_id]

    @staticmethod
    def _create_link_map(nodes):
        link_map = {}

        for src_node, config in nodes.items():
            for src_orientation, iface in config.links.items():
                if iface.mode != InterfaceMode.Station:
                    continue  # Avoid counting links twice

                dst_node, dst_orientation = iface.destination

                src = f"{src_node}.{src_orientation}"
                dst = f"{dst_node}.{dst_orientation}"

                assert (
                    dst_node in nodes
                ), f"Invalid link {src!r}<->{dst!r}: {dst_node!r} not defined"

                assert (
                    src not in link_map
                ), f"Duplicated use: Interface {src!r} is already linked to {link_map[src]!r}"
                assert (
                    dst not in link_map
                ), f"Duplicated use: Interface {dst!r} is already linked to {link_map[dst]!r}"

                link_map[src] = dst
                link_map[dst] = src

                assert (
                    dst_orientation not in nodes[dst_node].links
                ), f"Link {dst!r} already used ({nodes[dst_node].links!r})"
                nodes[dst_node].links[dst_orientation] = Interface(
                    mode=InterfaceMode.Ap, destination=(src_node, src_orientation)
                )

        return link_map
