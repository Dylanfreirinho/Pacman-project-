from .mqtt_client import send_controller_status
import pygame

# controller class to manage player input and MQTT communication
class Controller:
    def __init__(self, player_id, playerobj, mqtt_client, joystick=None, keymap=None):
        self.player_id = player_id
        self.playerobj = playerobj
        self.client = mqtt_client
        self.joystick = joystick
        self.keymap = keymap
        self.DEADZONE = 0.4

    
    # handle keyboard input
    def handle_keyboard_input(self, event):
        if (not self.keymap):
            return
        
        # when keyboard button is pressed it sends an input to the MQTT
        if (event.type == pygame.KEYDOWN and event.key in self.keymap):
            action = self.keymap[event.key]
            self.playerobj.set_direction(action)
            send_controller_status(self.client, self.player_id, action)
        
        elif (event.type == pygame.KEYUP and event.key in self.keymap):
            action = "STOP"
            self.playerobj.set_direction(action)
            send_controller_status(self.client, self.player_id, action)

    # handle joystick input
    # source for the bug fix:  ChatGPT - New chat. (29-12-2025). ChatGPT. https://chatgpt.com/share/6952a49b-9a24-8003-a54a-cc4ca6884bad
    # source for the dead zone: ChatGPT - Begrip tiles in Pygame prompt: begrip deadzone. (02-01-2026). ChatGPT. https://chatgpt.com/share/695cda29-e42c-8003-96f7-3814693af88a
    # source for the axis: ChatGPT - Begrip tiles in Pygame prompt: begrip axis. (02-01-2026). ChatGPT. https://chatgpt.com/share/695cda29-e42c-8003-96f7-3814693af88a
    def handle_joystick_input(self, event):
        # filter joystick events only
        if (event.type != pygame.JOYAXISMOTION):
            return
        
        # ignores the event if the instance id is not the same as the controllers
        if (event.instance_id != self.joystick.get_instance_id()):
            return 
        
        x = self.joystick.get_axis(0) # left and right horizontal axis
        y = self.joystick.get_axis(1) # up and down vertical axis

        # analog joystick input into one direction using a deadzone
        axis, value = ('x', x) if abs(x) > abs(y) else ('y', y)
        if (abs(value) < self.DEADZONE):
            action = "STOP"
        else:
            if (axis == 'x'):
                action = "LEFT" if value < 0 else "RIGHT"
            else:
                action = "UP" if value < 0 else "DOWN"
        
        if (action != self.playerobj.direction):
            self.playerobj.set_direction(action)
            send_controller_status(self.client, self.player_id, action)

    # function to handle key events for the controller 
    def handle_events(self, event):
        if (self.joystick is None):
            self.handle_keyboard_input(event)
        else:
            self.handle_joystick_input(event)

    



        

        