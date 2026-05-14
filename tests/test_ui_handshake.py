"""
tests/test_ui_handshake.py
Tests for SCRUM-85: AppUI._handle_ws_status_change auto-sends HANDSHAKE_PAYLOAD.

All GUI and network dependencies are stubbed at sys.modules level before
importing ui so no display or real WebSocket server is required.
"""
import sys
import unittest
from unittest.mock import MagicMock, patch

# ---------------------------------------------------------------------------
# Stub out every module that would require a display or network at import time.
# These must be set before 'import ui' is executed.
# ---------------------------------------------------------------------------
_tk_stub = MagicMock(name="tkinter")
_ttk_stub = MagicMock(name="tkinter.ttk")
_scrolledtext_stub = MagicMock(name="tkinter.scrolledtext")
_ws_stub = MagicMock(name="ws_client")
_http_stub = MagicMock(name="http_client")
_websocket_stub = MagicMock(name="websocket")

for _name, _mod in [
    ("tkinter", _tk_stub),
    ("tkinter.ttk", _ttk_stub),
    ("tkinter.scrolledtext", _scrolledtext_stub),
    ("ws_client", _ws_stub),
    ("http_client", _http_stub),
    ("websocket", _websocket_stub),
]:
    sys.modules[_name] = _mod

import ui  # noqa: E402  (must come after sys.modules stubs)

from utilities import HANDSHAKE_PAYLOAD  # noqa: E402


def _make_app() -> ui.AppUI:
    """Instantiate AppUI with WebSocketManager and HttpClient patched out."""
    with patch("ui.WebSocketManager"), patch("ui.HttpClient"):
        return ui.AppUI()


class TestHandleWsStatusChangeConnected(unittest.TestCase):
    """connected=True must auto-send HANDSHAKE_PAYLOAD."""

    def setUp(self):
        self.app = _make_app()
        self.mock_ws = MagicMock(name="ws_manager")
        self.app.ws_manager = self.mock_ws

    def test_sends_handshake_payload_on_connect(self):
        self.app._handle_ws_status_change(True)
        self.mock_ws.send_json.assert_called_once_with(HANDSHAKE_PAYLOAD)

    def test_sets_ws_connected_true(self):
        self.app._handle_ws_status_change(True)
        self.assertTrue(self.app.ws_connected)


class TestHandleWsStatusChangeDisconnected(unittest.TestCase):
    """connected=False must NOT trigger send_json."""

    def setUp(self):
        self.app = _make_app()
        self.mock_ws = MagicMock(name="ws_manager")
        self.app.ws_manager = self.mock_ws

    def test_does_not_send_on_disconnect(self):
        self.app._handle_ws_status_change(False)
        self.mock_ws.send_json.assert_not_called()

    def test_sets_ws_connected_false(self):
        self.app.ws_connected = True
        self.app._handle_ws_status_change(False)
        self.assertFalse(self.app.ws_connected)


if __name__ == "__main__":
    unittest.main()
