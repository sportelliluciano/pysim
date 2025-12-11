from fastapi import Path
from typing_extensions import Annotated

from pysim.app import app


@app.get("/nodes")
def get_network():
    return app.state.ui_service.get_network()


@app.get("/nodes/{container_id}/config")
def get_config(container_id: Annotated[str, Path(title="Unique ID of node")]):
    return app.state.node_config_service.get_container_config(container_id)
