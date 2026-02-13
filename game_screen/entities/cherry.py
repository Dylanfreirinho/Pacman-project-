import pygame
from .object_base import ObjectBase


class Cherry(ObjectBase):
    def __init__(self, position, sprite: pygame.Surface | None = None, speed_multiplier: float = 2.0):
        super().__init__(position, (255, 0, 0))
        self.sprite = sprite
        self.speed_multiplier = speed_multiplier

    def get_rect(self, tile_size: int) -> pygame.Rect:
        size = int(tile_size * 0.6)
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

        cx = int(self.x * tile_size + tile_size / 2)
        cy = int(self.y * tile_size + tile_size / 2)

        offset = int(tile_size * 0.25)
        radius = int(tile_size * 0.30)

        left_center = (cx - offset, cy + offset)
        right_center = (cx + offset, cy + offset)

        pygame.draw.line(screen, (0, 200, 0), (cx, cy - offset), left_center, 3)
        pygame.draw.line(screen, (0, 200, 0), (cx, cy - offset), right_center, 3)

        pygame.draw.circle(screen, self.color, left_center, radius)
        pygame.draw.circle(screen, self.color, right_center, radius)
