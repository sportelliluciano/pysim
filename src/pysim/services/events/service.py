import queue
import threading

from .model.event import Event


class NodeEventsService:
    def __init__(self):
        self.events = {}
        self.status = {}
        self._queue = queue.Queue()
        self._thread = threading.Thread(
            name="node-events-service", target=self._main_thread
        )
        self._thread.start()

    def clear(self):
        self.events = {}
        self.status = {}

    def add_events(self, node_id, events):
        self._queue.put((self._add_events, node_id, events))

    def post_status(self, node_id, events):
        self._queue.put((self._update_status, node_id, events))

    def get_events(self, node_id, device=None, stream=None):
        node_events = self.events.get(node_id, {})
        if device:
            events = node_events.get(device, [])
        else:
            events = sorted(
                sum(node_events.values(), start=[]),
                key=lambda e: e.timestamp,
            )

        if not stream:
            return [event.json() for event in events]

        return [event.json() for event in events if event.stream == stream]

    def get_status(self, node_id, device=None):
        if status := self.status.get(node_id):
            if device:
                if device in status:
                    return status[device].data
                return {}
            else:
                return {k: v.data for k, v in status.items()}
        return {}

    def _main_thread(self):
        while request := self._queue.get():
            handler, *args = request
            handler(*args)

    def _add_events(self, node_id, events):
        if node_id not in self.events:
            self.events[node_id] = {}

        for event in events:
            event = Event(**event)
            events_list = self.events[node_id].get(event.source, [])
            events_list.append(event)
            self.events[node_id][event.source] = events_list

    def _update_status(self, node_id, status_updates):
        if node_id not in self.status:
            self.status[node_id] = {}

        for status_update in status_updates:
            event = Event(**status_update)
            self.status[node_id][event.source] = event
