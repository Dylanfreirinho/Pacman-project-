import unittest

import pygame
from game_screen.engine.collision import detect, CollisionResult


class MockObject:
    def __init__(self, obj_type, rect):
        self.type = obj_type # The type object (Pacman, wall)
        self.rect = rect # The location of the object and the size)

class TestCollision:
    def test_collision_when_rectangles_overlap(self):
        obj1 = MockObject(
            "pacman",
            pygame.Rect(10, 10, 32, 32),
        )

        obj2 = MockObject(
            "wall",
            pygame.Rect(10, 10, 32, 32),
        )

        result = detect(obj1, obj2)
        assert result.collision is True