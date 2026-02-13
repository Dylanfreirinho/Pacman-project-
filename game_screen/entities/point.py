import pygame
from .object_base import ObjectBase


class Point(ObjectBase):
    def __init__(self, position, sprite: pygame.Surface | None = None, value: int = 10):
        super().__init__(position, (255, 255, 0))
        self.sprite = sprite
        self.value = value

    def get_rect(self, tile_size: int) -> pygame.Rect:
        size = int(tile_size * 0.45)
        px = int(self.x * tile_size + (tile_size - size) / 2)
        py = int(self.y * tile_size + (tile_size - size) / 2)
        return pygame.Rect(px, py, size, size)

    def draw(self, screen: pygame.Surface, tile_size: int = 32) -> None:
        if self.sprite:
            rect = self.sprite.get_rect()
            rect.center = (
                int(self.x * tile_size + tile_size / 2),
                int(self.y * tile_size + tile_size / 2),
            )
            screen.blit(self.sprite, rect)
            return

        center = (
            int(self.x * tile_size + tile_size / 2),
            int(self.y * tile_size + tile_size / 2),
        )
        radius = max(4, int(tile_size * 0.18))
        pygame.draw.circle(screen, self.color, center, radius)
