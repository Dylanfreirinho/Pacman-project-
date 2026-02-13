import pygame

pygame.init()

WIDTH = 1200
HEIGHT = 970
screen = pygame.display.set_mode([WIDTH, HEIGHT])
timer = pygame.time.Clock()
fps = 60
font = pygame.font.SysFont('freesansbold.tff', 20)
background = pygame.image.load('../../docs/playground_pacman.png')

run = True
while run:
    timer.tick(fps)

    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.flip()
pygame.quit()
