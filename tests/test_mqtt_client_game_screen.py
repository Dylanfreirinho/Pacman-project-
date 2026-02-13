import unittest
from unittest.mock import MagicMock
from game_screen.mqtt.mqtt_client import send_game_status

# sending game status publishes correct MQTT messages
class TestSendGameStatusStarted(unittest.TestCase):
    def test_publish_expected_topic_and_payload(self):
        self.mock_client = MagicMock()
        self.event = MagicMock()
        self.running = True
        if self.running:
            send_game_status(self.mock_client, "START")
        self.mock_client.publish.assert_called_once_with("pacman/state", f'{{"state": "STARTED"}}')
    


    
    


