import pygame


class Scoreboard:
    def __init__(self, font_name: str = "Arial", font_size: int = 18):
        self.font = pygame.font.SysFont(font_name, font_size)

    def draw(self, screen: pygame.Surface, players, start_x: int = 300, start_y: int = 18):
        spacing = 140
        for idx, p in enumerate(players):
            text = self.font.render(f"P{idx + 1} Score: {p.score}", True, (255, 255, 255))
            screen.blit(text, (start_x + idx * spacing, start_y))
