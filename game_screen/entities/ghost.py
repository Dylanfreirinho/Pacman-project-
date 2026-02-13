import pygame
import random
from .object_base import ObjectBase
import math


class Ghost(ObjectBase):

    def __init__(self, ghost_id, color, position, sprite: pygame.Surface | None = None):
        super().__init__(position, color)
        self.ghost_id = ghost_id
        self.sprite = sprite
        self.move_cooldown = 0
        self.prev_move = (0, 0)  # <-- hier toevoegen
        self.start_x, self.start_y = position
        self.x, self.y = position
        self.color = color

    def reset_position(self):
        self.x = self.start_x
        self.y = self.start_y

    def get_rect(self, tile_size):
        return pygame.Rect(
            self.x * tile_size,
            self.y * tile_size,
            tile_size,
            tile_size
        )


    def move_towards_player(self, player, maze):
        # Cooldown so the ghosts doesn't move every single frame
        if self.move_cooldown > 0:
            self.move_cooldown -= 1
            return

        self.move_cooldown = 5  # wait few frames before moving again

        speed = 0.3

        # Possible directions: right, left, down, up
        moves = [
            (speed, 0),
            (-speed, 0),
            (0, speed),
            (0, -speed),
        ]

        # Avoid instantly reversing direction
        reverse_move = (-self.prev_move[0], -self.prev_move[1])

        def distance_to_player_after(move):
            next_x = self.x + move[0]
            next_y = self.y + move[1]
            return (player.x - next_x) ** 2 + (player.y - next_y) ** 2

        # Try the best moves first
        moves.sort(key=distance_to_player_after)

        for move_x, move_y in moves:
            if (move_x, move_y) == reverse_move:
                continue

            next_x = self.x + move_x
            next_y = self.y + move_y

            if not self._is_collision(next_x, next_y, maze):
                self.x = next_x
                self.y = next_y
                self.prev_move = (move_x, move_y)
                return

        # If no good moves works, try a random
        random.shuffle(moves)
        for move_x, move_y in moves:
            if (move_x, move_y) == reverse_move:
                continue

            next_x = self.x + move_x
            next_y = self.y + move_y

            if not self._is_collision(next_x, next_y, maze):
                self.x = next_x
                self.y = next_y
                self.prev_move = (move_x, move_y)
                return

        # If nothing works
        self.prev_move = (0, 0)

    def _is_collision(self, x, y, maze):
        tile = maze.tile_size

        # Build a rect on the next position to test wall collision
        test_rect = pygame.Rect(
            x * tile,
            y * tile,
            tile,
            tile
        )

        for wall_rect in maze.wall_rects:
            if test_rect.colliderect(wall_rect):
                return True

        return False


    def draw(self, screen: pygame.Surface, tile_size: int = 32) -> None:
        if self.sprite:
            rect = self.sprite.get_rect()
            rect.center = (
                int(self.x * tile_size + tile_size / 2),
                int(self.y * tile_size + tile_size / 2),
            )
            screen.blit(self.sprite, rect)
            return

        left = int(self.x * tile_size + tile_size * 0.05)
        top = int(self.y * tile_size + tile_size * 0.05)
        width = int(tile_size * 0.90)
        height = int(tile_size * 0.90)

        body_rect = pygame.Rect(left, top + height // 3, width, height // 2)
        pygame.draw.rect(screen, self.color, body_rect)

        center = (left + width // 2, top + height // 3)
        radius = width // 2
        pygame.draw.circle(screen, self.color, center, radius)
