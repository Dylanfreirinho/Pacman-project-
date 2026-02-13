import os
import random
import pygame

from game_screen.engine.maze import Maze
from game_screen.engine.scoreboard import Scoreboard
from game_screen.entities.player import Player
from game_screen.entities.ghost import Ghost
from game_screen.entities.cherry import Cherry
from game_screen.entities.point import Point
from game_screen.ui.start_screen import run_start_screen

from game_screen.mqtt.mqtt_client import (
    client as game_client,
    connect_game_screen_mqtt,
    send_game_status,
    send_life_status_per_player,
    send_join_status
)
from controller_app.controller import Controller
from controller_app.key_mapping import key_mappings
from controller_app.mqtt_client import client as controller_client, connect_controller_mqtt_client

HUD_HEIGHT = 60
FPS = 60

# 🍒 Cherry boost settings
CHERRY_SPEED_MULTIPLIER = 4.0
CHERRY_BOOST_DURATION_MS = 5000  # 5 seconds

# 🍒 Cherry respawn settings
CHERRY_TARGET_COUNT = 2
CHERRY_RESPAWN_DELAY_MS = 20000  # 20 seconds

SPRITES_DIR = os.path.join(os.path.dirname(__file__), "assets", "sprites")
SOUNDS_DIR = os.path.join(os.path.dirname(__file__), "assets", "sounds")


def load_sprite(filename: str, tile_size: int, scale_factor: float = 1.2) -> pygame.Surface | None:
    path = os.path.join(SPRITES_DIR, filename)
    if not os.path.exists(path):
        print(f"[WARN] Sprite not found: {path}")
        return None

    image = pygame.image.load(path).convert_alpha()
    size = int(tile_size * scale_factor)
    image = pygame.transform.smoothscale(image, (size, size))
    return image


def create_demo_objects(maze: Maze, num_of_players: int):
    pacman_sprite = load_sprite("pacman.png", maze.tile_size, 0.8)
    pacman2_sprite = load_sprite("pacman2.png", maze.tile_size, 0.8)
    pacman3_sprite = load_sprite("pacman3.png", maze.tile_size, 0.8)
    pacman4_sprite = load_sprite("pacman4.png", maze.tile_size, 0.8)

    ghost_red_sprite = load_sprite("ghost_red.png", maze.tile_size, 0.8)
    cherry_sprite = load_sprite("cherry.png", maze.tile_size, 1.2)
    dot_sprite = load_sprite("dot.png", maze.tile_size, 1.4)
    heart_sprite = load_sprite("heart.png", maze.tile_size, 0.8)

    players = []
    start_x = maze.cols // 2 - num_of_players
    pacman_sprites = [pacman_sprite, pacman2_sprite, pacman3_sprite, pacman4_sprite]

    for i in range(num_of_players):
        players.append(
            Player(
                player_id=f"player{i + 1}",
                color=(255, 255, 0),
                position=(start_x + i * 2, maze.rows - 4),
                sprite=pacman_sprites[i % len(pacman_sprites)],
            )
        )

    ghosts = [
        Ghost("g1", (255, 0, 0), (maze.cols // 2 - 2, maze.rows // 2), sprite=ghost_red_sprite),
        Ghost("g2", (255, 0, 0), (maze.cols // 4 + 2, maze.rows // 2), sprite=ghost_red_sprite),
    ]

    cherries: list[Cherry] = []
    points: list[Point] = []

    return players, ghosts, cherries, points, heart_sprite, dot_sprite, cherry_sprite


def generate_points_from_maze(maze: Maze, dot_sprite, players, ghosts, cherries):
    blocked = {(int(p.x), int(p.y)) for p in players}
    blocked |= {(int(g.x), int(g.y)) for g in ghosts}
    blocked |= {(int(c.x), int(c.y)) for c in cherries}

    points: list[Point] = []
    for (x, y) in maze.get_walkable_tiles(hud_height=HUD_HEIGHT):
        if (x, y) in blocked:
            continue
        points.append(Point((x, y), sprite=dot_sprite, value=10))
    return points


def get_valid_cherry_tiles(maze: Maze, players, ghosts, cherries):
    """
    Returns a list of valid tiles where a cherry can spawn:
    - walkable tiles only
    - not in HUD area
    - not on player/ghost tiles
    - not on existing cherry tiles
    """
    walkable = maze.get_walkable_tiles(hud_height=HUD_HEIGHT)

    blocked = {(int(p.x), int(p.y)) for p in players}
    blocked |= {(int(g.x), int(g.y)) for g in ghosts}
    blocked |= {(int(c.x), int(c.y)) for c in cherries}

    valid = [pos for pos in walkable if pos not in blocked]
    return valid


def spawn_one_cherry(maze: Maze, cherry_sprite, players, ghosts, cherries):
    valid_tiles = get_valid_cherry_tiles(maze, players, ghosts, cherries)
    if not valid_tiles:
        return None

    x, y = random.choice(valid_tiles)
    return Cherry((x, y), sprite=cherry_sprite, speed_multiplier=CHERRY_SPEED_MULTIPLIER)


def fill_cherries_to_target(maze: Maze, cherry_sprite, players, ghosts, cherries, target_count: int):
    while len(cherries) < target_count:
        new_cherry = spawn_one_cherry(maze, cherry_sprite, players, ghosts, cherries)
        if not new_cherry:
            break
        cherries.append(new_cherry)


def draw_lives(screen, players, heart_sprite, tile_size):
    font = pygame.font.SysFont("Arial", 10)

    # HUD layout
    hud_x = 10
    hud_y = 0
    row_height = 13

    label_offset_y = 5
    label_width = 40

    heart_gap = 20
    heart_step = tile_size + heart_gap

    for index, player in enumerate(players):
        row_y = hud_y + index * row_height

        # Draw player label
        label_text = f"P{index + 1}:"
        label_surface = font.render(label_text, True, (255, 255, 255))
        screen.blit(label_surface, (hud_x, row_y + label_offset_y))

        # Draw the hearts
        hearts_x = hud_x + label_width
        for life_index in range(player.lives):
            heart_x = hearts_x + life_index * heart_step
            screen.blit(heart_sprite, (heart_x, row_y))



def main():
    pygame.init()

    # MQTT (can fail without crashing)
    connect_game_screen_mqtt()
    connect_controller_mqtt_client()

    pygame.joystick.init()
    is_hover_playing = False

    # Safe audio init
    audio_ok = True
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print(f"[WARN] Audio disabled: {e}")
        audio_ok = False

    hover_sound = None
    if audio_ok:
        try:
            pygame.mixer.music.load(os.path.join(SOUNDS_DIR, "pacman_background_music.wav"))
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)

            hover_sound = pygame.mixer.Sound(os.path.join(SOUNDS_DIR, "pacman_float_sound.wav"))
            hover_sound.set_volume(0.8)
        except Exception as e:
            print(f"[WARN] Audio files missing or failed to load: {e}")
            hover_sound = None

    maze = Maze()
    screen = pygame.display.set_mode((maze.width, maze.height))
    pygame.display.set_caption("Pac-Man")
    clock = pygame.time.Clock()

    # ✅ START SCREEN
    should_start = run_start_screen(screen, clock, maze.width, maze.height)
    if not should_start:
        pygame.quit()
        return

    num_of_players = 1
    players, ghosts, cherries, points, heart_sprite, dot_sprite, cherry_sprite = create_demo_objects(
        maze, num_of_players
    )

    # Start with 2 cherries
    fill_cherries_to_target(maze, cherry_sprite, players, ghosts, cherries, CHERRY_TARGET_COUNT)

    # Pellets exclude cherry tiles too
    points = generate_points_from_maze(maze, dot_sprite, players, ghosts, cherries)

    scoreboard = Scoreboard()

    controllers = [
        Controller(
            player_id="player1",
            playerobj=players[0],
            mqtt_client=controller_client,
            joystick=None,
            keymap=key_mappings[0],
        )
    ]

    joystick_count = pygame.joystick.get_count()
    for i in range(1, num_of_players):
        joystick = None
        if i - 1 < joystick_count and joystick_count > 0:
            joystick = pygame.joystick.Joystick(i - 1)
            joystick.init()

        controllers.append(
            Controller(
                player_id=f"player{i + 1}",
                playerobj=players[i],
                mqtt_client=controller_client,
                joystick=joystick,
            )
        )

    # Respawn queue: list of timestamps (ms) when a cherry should respawn
    scheduled_cherry_respawns: list[int] = []

    running = True
    send_game_status(game_client, "Started")

    while running:
        clock.tick(FPS)
        now = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                send_game_status(game_client, "Ended")

            for controller in controllers:
                controller.handle_events(event)

        # ✅ Handle scheduled cherry respawns
        # Spawn one cherry for each expired timer (if we have space below target)
        while scheduled_cherry_respawns and scheduled_cherry_respawns[0] <= now:
            scheduled_cherry_respawns.pop(0)
            if len(cherries) < CHERRY_TARGET_COUNT:
                new_cherry = spawn_one_cherry(maze, cherry_sprite, players, ghosts, cherries)
                if new_cherry:
                    cherries.append(new_cherry)

        screen.fill((0, 0, 0))
        maze.draw(screen)

        # HUD
        pygame.draw.rect(screen, (0, 0, 0), (0, 0, maze.width, HUD_HEIGHT))
        pygame.draw.rect(screen, (255, 255, 255), (0, 0, maze.width, HUD_HEIGHT), 2)

        draw_lives(screen, players, heart_sprite, maze.tile_size)
        scoreboard.draw(screen, players)

        for point in points:
            point.draw(screen, maze.tile_size)

        for cherry in cherries:
            cherry.draw(screen, maze.tile_size)

        for player in players:
            send_join_status(game_client, player.player_id)

        for player in players[:]:
            player_rect = player.get_rect(maze.tile_size)

            # pellet pickup
            for point in points[:]:
                if player_rect.colliderect(point.get_rect(maze.tile_size)):
                    player.score += point.value
                    points.remove(point)

            # cherry pickup -> speed boost + schedule respawn
            for cherry in cherries[:]:
                if player_rect.colliderect(cherry.get_rect(maze.tile_size)):
                    player.activate_speed_boost(
                        multiplier=cherry.speed_multiplier,
                        duration_ms=CHERRY_BOOST_DURATION_MS,
                    )
                    cherries.remove(cherry)

                    # schedule respawn after 20 seconds
                    scheduled_cherry_respawns.append(now + CHERRY_RESPAWN_DELAY_MS)
                    scheduled_cherry_respawns.sort()
                    break

            # ghosts + collision
            for ghost in ghosts:
                ghost.move_towards_player(player, maze)
                ghost.draw(screen, maze.tile_size)

                if player_rect.colliderect(ghost.get_rect(maze.tile_size)):
                    player.lives -= 1
                    send_life_status_per_player(game_client, player.player_id, player.lives)
                    player.x, player.y = maze.cols // 2, maze.rows - 4
                    for g in ghosts:
                        g.reset_position()

                    if player.lives <= 0:
                        players.remove(player)

                    if not players:
                        send_game_status(game_client, "CLOSED")
                        running = False
                    break

        # win condition
        if running and not points:
            send_game_status(game_client, "WIN")
            running = False

        any_moved = False
        for player in players:
            prev_x, prev_y = player.x, player.y
            player.move(maze=maze, hud_height=HUD_HEIGHT)
            player.draw(screen, maze.tile_size)
            if player.x != prev_x or player.y != prev_y:
                any_moved = True

        if hover_sound:
            if any_moved and not is_hover_playing:
                hover_sound.play(-1)
                is_hover_playing = True
            elif not any_moved and is_hover_playing:
                hover_sound.stop()
                is_hover_playing = False

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
