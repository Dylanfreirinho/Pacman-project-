import math
import pygame
from .object_base import ObjectBase

HUD_HEIGHT = 60


class Player(ObjectBase):
    def __init__(self, player_id, color, position, sprite: pygame.Surface | None = None):
        super().__init__(position, color)
        self.player_id = player_id
        self.lives = 3
        self.score = 0
        self.direction = "STOP"
        self.sprite = sprite

        # Speed system
        self.base_speed = 0.05
        self.speed_multiplier = 1.0
        self.boost_end_time = 0

    def get_rect(self, tile_size):
        # Convert tile position to pixel position
        x_pixels = self.x * tile_size
        y_pixels = self.y * tile_size

        # Convert a tile sized hitbox for collision detection
        return pygame.Rect(x_pixels, y_pixels, tile_size, tile_size)

    def set_direction(self, direction: str) -> None:
        self.direction = direction.upper()

    def activate_speed_boost(self, multiplier: float, duration_ms: int):
        self.speed_multiplier = multiplier
        self.boost_end_time = pygame.time.get_ticks() + duration_ms

    def _update_speed_boost(self):
        if self.boost_end_time > 0 and pygame.time.get_ticks() > self.boost_end_time:
            self.speed_multiplier = 1.0
            self.boost_end_time = 0

    def move(self, speed: float | None = None, maze=None, hud_height=0) -> None:
        self._update_speed_boost()

        if maze is None:
            return

        # Calculate final speed (base speed + possible speed boost)
        move_speed = self.base_speed * self.speed_multiplier

        # Pick movement direction
        dx, dy = 0, 0
        if self.direction == "LEFT":
            dx = -move_speed
        elif self.direction == "RIGHT":
            dx = move_speed
        elif self.direction == "UP":
            dy = -move_speed
        elif self.direction == "DOWN":
            dy = move_speed
        else:
            return # No direction, No movement

        # New tile position
        next_x = self.x + dx
        next_y = self.y + dy

        # Block movement into the HUD area (top part of the screen)
        hud_limit_tiles = hud_height / maze.tile_size
        if next_y < hud_limit_tiles:
            return

        tile = maze.tile_size

        # Smaller hitbox to make movement feel smoother
        padding = 4
        hitbox_size = tile - (padding * 2)

        pacman_rect = pygame.Rect(
            next_x * tile + padding,
            next_y * tile + padding,
            hitbox_size,
            hitbox_size
        )

        # Stop movement if pacman hit wall
        for wall_rect in maze.wall_rects:
            if pacman_rect.colliderect(wall_rect):
                return

        # Apply movement
        self.x = next_x
        self.y = next_y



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
        radius = int(tile_size * 0.6)

        pygame.draw.circle(screen, self.color, center, radius)

        mouth_angle = math.radians(40)

        if self.direction == "LEFT":
            start_angle = math.pi + mouth_angle
            end_angle = math.pi - mouth_angle
        elif self.direction == "RIGHT":
            start_angle = -mouth_angle
            end_angle = mouth_angle
        elif self.direction == "UP":
            start_angle = -math.pi / 2 - mouth_angle
            end_angle = -math.pi / 2 + mouth_angle
        elif self.direction == "DOWN":
            start_angle = math.pi / 2 + mouth_angle
            end_angle = math.pi / 2 - mouth_angle
        else:
            start_angle = -mouth_angle
            end_angle = mouth_angle

        x, y = center
        p2 = (
            int(x + radius * math.cos(start_angle)),
            int(y + radius * math.sin(start_angle)),
        )
        p3 = (
            int(x + radius * math.cos(end_angle)),
            int(y + radius * math.sin(end_angle)),
        )

        pygame.draw.polygon(screen, (0, 0, 0), [(x, y), p2, p3])
