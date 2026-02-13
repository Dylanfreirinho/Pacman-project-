import pytest
import pygame
from unittest.mock import MagicMock, patch
from controller_app.controller import Controller
from controller_app.key_mapping import key_mappings


# test the keyboard behavior and sends a message
def test_with_keyboard_mqtt():
    mock_client = MagicMock()
    mock_player = MagicMock()
    mock_player.direction = "STOP"

    controller = Controller(
        player_id="player1",
        playerobj=mock_player,
        mqtt_client=mock_client,
        joystick=None,
        keymap=key_mappings[0]
    )

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_UP)

    with patch("controller_app.controller.send_controller_status") as mock_send:
        controller.handle_events(event)

    mock_send.assert_called_once_with(mock_client, "player1", "UP")

# test the keyboard behavior with other keys than the first one
def test_with_keyboard_second_keymap():
    mock_client = MagicMock()
    mock_player = MagicMock()
    mock_player.direction = "STOP"

    controller = Controller(
        player_id="player2",
        playerobj=mock_player,
        mqtt_client=mock_client,
        joystick=None,
        keymap=key_mappings[1]
    )

    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w)

    with patch("controller_app.controller.send_controller_status") as mock_send:
        controller.handle_events(event)

    mock_send.assert_called_once_with(mock_client, "player2", "UP")


# test the joystick behavior and sends a message
def test_with_joystick_mqtt():
    mock_client = MagicMock()
    mock_player = MagicMock()
    mock_player.direction = "STOP"

    mock_joystick = MagicMock()
    mock_joystick.get_instance_id.return_value = 1
    mock_joystick.get_axis.side_effect = [0.0, -1.0] # x=0 and y=1 means UP

    controller = Controller(
        player_id="player3",
        mqtt_client=mock_client,
        playerobj=mock_player,
        joystick=mock_joystick,
        keymap=None
    )
    
    event = pygame.event.Event(pygame.JOYAXISMOTION, instance_id = 1, axis=1, value=-1.0)

    with patch("controller_app.controller.send_controller_status") as mock_send:
        controller.handle_events(event)
    
    mock_send.assert_called_once_with(mock_client, "player3", "UP")


    # source about the bug fixes:
    #  ChatGPT - Fix pytest Command Not Found. (z.d.). ChatGPT. https://chatgpt.com/share/695d7853-b350-8003-8160-bfd071682444