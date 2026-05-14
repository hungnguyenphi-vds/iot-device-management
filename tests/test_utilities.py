"""
tests/test_utilities.py
Tests for SCRUM-85: HANDSHAKE_PAYLOAD constant and DEFAULT_COMMANDS list.
"""
import unittest

from utilities import DEFAULT_COMMANDS, HANDSHAKE_PAYLOAD


class TestHandshakePayload(unittest.TestCase):
    """HANDSHAKE_PAYLOAD structure and content."""

    def test_has_required_keys(self):
        self.assertIn("action", HANDSHAKE_PAYLOAD)
        self.assertIn("clientId", HANDSHAKE_PAYLOAD)
        self.assertIn("version", HANDSHAKE_PAYLOAD)
        self.assertIn("token", HANDSHAKE_PAYLOAD)

    def test_action_is_handshake(self):
        self.assertEqual(HANDSHAKE_PAYLOAD["action"], "handshake")


class TestDefaultCommands(unittest.TestCase):
    """DEFAULT_COMMANDS list length and content (SCRUM-85 additions)."""

    def test_has_exactly_six_entries(self):
        self.assertEqual(len(DEFAULT_COMMANDS), 6)

    def test_index_5_name_is_handshake(self):
        self.assertEqual(DEFAULT_COMMANDS[5]["name"], "Handshake")

    def test_handshake_entry_payload_is_handshake_payload_object(self):
        """The Handshake entry must reference the same HANDSHAKE_PAYLOAD dict."""
        self.assertIs(DEFAULT_COMMANDS[5]["payload"], HANDSHAKE_PAYLOAD)

    def test_existing_commands_still_present(self):
        names = [cmd["name"] for cmd in DEFAULT_COMMANDS]
        for expected in ("Ping", "Login", "Subscribe", "Echo", "HTTP POST sample"):
            self.assertIn(expected, names, msg=f"Missing command: {expected}")


if __name__ == "__main__":
    unittest.main()
