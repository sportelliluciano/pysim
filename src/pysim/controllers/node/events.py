from typing import List

from fastapi import Path
from typing_extensions import Annotated

from pysim.app import app


@app.post("/nodes/{node_id}/events")
def post_events(
    node_id: Annotated[str, Path(title="Unique ID of node")],
    events: List[dict],
):
    return app.state.events_service.add_events(node_id, events)


@app.post("/nodes/{node_id}/status")
def post_status(
    node_id: Annotated[str, Path(title="Unique ID of node")],
    updates: List[dict],
):
    return app.state.events_service.post_status(node_id, updates)


@app.get("/nodes/{node_id}/events")
def get_node_events(
    node_id: Annotated[str, Path(title="Unique ID of node")],
    stream: str,
):
    return app.state.events_service.get_events(node_id, stream=stream)


@app.get("/nodes/{node_id}/events/{device}")
def get_events(
    node_id: Annotated[str, Path(title="Unique ID of node")],
    stream: str,
    device: Annotated[str, Path(title="Device (north, east, south, west, center)")],
):
    return app.state.events_service.get_events(node_id, device=device, stream=stream)


@app.get("/nodes/{node_id}/status")
def get_node_status(
    node_id: Annotated[str, Path(title="Unique ID of node")],
):
    return app.state.events_service.get_status(node_id)


@app.get("/nodes/{node_id}/status/{device}")
def get_status(
    node_id: Annotated[str, Path(title="Unique ID of node")],
    device: Annotated[str, Path(title="Device (north, east, south, west, center)")],
):
    return app.state.events_service.get_status(node_id, device)


@app.post("/clear")
def clear_simulator():
    return app.state.events_service.clear()
