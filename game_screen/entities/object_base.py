import pygame


class ObjectBase:
    def __init__(self, position, color):
        self.x, self.y = position
        self.color = color

    def draw(self, screen: pygame.Surface, tile_size: int = 32) -> None:
        center = (
            int(self.x * tile_size + tile_size / 2),
            int(self.y * tile_size + tile_size / 2),
        )
        radius = int(tile_size * 0.25)
        pygame.draw.circle(screen, self.color, center, radius)
