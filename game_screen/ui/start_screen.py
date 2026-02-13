import pygame


class Button:
    def __init__(self, rect: pygame.Rect, text: str, font: pygame.font.Font):
        self.rect = rect
        self.text = text
        self.font = font

    def draw(self, screen: pygame.Surface, is_hovered: bool):
        # Button fill
        fill_color = (40, 40, 40) if not is_hovered else (70, 70, 70)
        pygame.draw.rect(screen, fill_color, self.rect, border_radius=12)

        # Button border
        pygame.draw.rect(screen, (255, 255, 255), self.rect, width=2, border_radius=12)

        # Text
        label = self.font.render(self.text, True, (255, 255, 255))
        label_rect = label.get_rect(center=self.rect.center)
        screen.blit(label, label_rect)

    def is_clicked(self, event: pygame.event.Event) -> bool:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(event.pos)
        return False


def run_start_screen(screen: pygame.Surface, clock: pygame.time.Clock, width: int, height: int) -> bool:
    """
    Returns True when PLAY is pressed, False if the window is closed.
    """
    title_font = pygame.font.SysFont("Arial", 48, bold=True)
    btn_font = pygame.font.SysFont("Arial", 28, bold=True)
    hint_font = pygame.font.SysFont("Arial", 16)

    btn_w, btn_h = 260, 70
    btn_rect = pygame.Rect((width - btn_w) // 2, (height - btn_h) // 2 + 40, btn_w, btn_h)
    play_button = Button(btn_rect, "PLAY", btn_font)

    running = True
    while running:
        clock.tick(60)

        mouse_pos = pygame.mouse.get_pos()
        hovered = play_button.rect.collidepoint(mouse_pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if play_button.is_clicked(event):
                return True

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return True
                if event.key == pygame.K_ESCAPE:
                    return False

        screen.fill((0, 0, 0))

        # Title
        title = title_font.render("PAC-MAN", True, (255, 255, 0))
        title_rect = title.get_rect(center=(width // 2, height // 2 - 80))
        screen.blit(title, title_rect)

        # Button
        play_button.draw(screen, hovered)

        # Hint
        hint = hint_font.render("Click PLAY or press Enter/Space", True, (200, 200, 200))
        hint_rect = hint.get_rect(center=(width // 2, height // 2 + 140))
        screen.blit(hint, hint_rect)

        pygame.display.flip()

    return False
