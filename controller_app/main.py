# The main file where the application will run
import pygame
# import paho.mqtt.client as mqtt
# from controller_app.controller import Controller
# from controller_app.key_mapping import key_maps
from controller_app.mqtt_client import client as controller_client
from controller_app.controller import Controller


# pygame being initialized




pygame.init()

pygame.joystick.init()



WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Controller")

font_size = 25
font = pygame.font.SysFont("Arial", font_size)

# function to draw text on the screen
# source Coding With Russ. (2023, April 16). How to use joysticks in PyGame [Video]. YouTube. https://www.youtube.com/watch?v=MLl9wzQ2Bcg
def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))



controllers = [
    Controller("player1", controller_client), # keyboard controller for player 1 as default
]

clock = pygame.time.Clock()
FPS = 60






run = True
while run:
    clock.tick(FPS)
    screen.fill(pygame.Color("navyblue"))

    draw_text("controllers connected: " + str(pygame.joystick.get_count()), font, pygame.Color("Azure"), 10, 10)



    for event in pygame.event.get():

        if event.type == pygame.JOYDEVICEADDED:
            joy = pygame.joystick.Joystick(event.device_index)
            joy.init()

            controllers.append(
                Controller(f"player{len(controllers)+1}", controller_client, joy)
                )

        for controller in controllers:
            controller.handle_events(event)
            

        

                
        if event.type == pygame.QUIT:
            run = False

    pygame.display.flip()

pygame.quit()