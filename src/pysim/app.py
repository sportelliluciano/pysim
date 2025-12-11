import json
import os

from fastapi import FastAPI

from pysim.models.config import Config
from pysim.services.events import NodeEventsService
from pysim.services.node_config import NodeConfigService
from pysim.services.ui.service import UiService


def create_app():
    new_app = FastAPI()
    config_file = os.environ.get("PYSIM_CONFIG_FILE", "/pysim/config.json")
    networks_path = os.environ.get("PYSIM_NETWORKS_DIR", "/pysim/networks")

    with open(config_file) as f:
        config = Config(networks_dir=networks_path, **json.load(f))

    new_app.state.ui_service = UiService(config.network)
    new_app.state.node_config_service = NodeConfigService(config.network)
    new_app.state.events_service = NodeEventsService()
    return new_app


app = create_app()
