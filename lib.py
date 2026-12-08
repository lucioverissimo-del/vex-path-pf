#Autor: Anna
"""Constantes e funcoes reutilizaveis do jogo."""

import pygame


TILE_SIZE = 32
HUD_HEIGHT = 64

EASY_LAYOUT = (
    "###############",
    "#.............#",
    "#.###.###.###.#",
    "#o....#.#....o#",
    "#.##..#.#..##.#",
    "#.....#.#.....#",
    "###.#.....#.###",
    "#...#.....#...#",
    "#.#...#...#...#",
    "#.....#.#.....#",
    "#.##..#.#..##.#",
    "#o....#.#....o#",
    "#.###.###.###.#",
    "#.............#",
    "###############",
)

MEDIUM_LAYOUT = (
    "###################",
    "#........#........#",
    "#o##.###.#.###.##o#",
    "#.................#",
    "#.##.#.#####.#.##.#",
    "#....#...#...#....#",
    "####.###.#.###.####",
    "#....#.......#....#",
    "#.##.#.#...#.#.##.#",
    "#.#....#...#....#.#",
    "#.#.##.#####.##.#.#",
    "#........#........#",
    "####.#.#.#.#.#.####",
    "#....#.#...#.#....#",
    "#.##.#.##.##.#.##.#",
    "#o.#...........#.o#",
    "#..#.###.#.###.#..#",
    "#.................#",
    "###################",
)

HARD_LAYOUT = (
    "#######################",
    "#..........#..........#",
    "#.###.####.#.####.###.#",
    "#o#.................#o#",
    "#.#.##.###.#.###.##.#.#",
    "#......#.......#......#",
    "####.#.#.#####.#.#.####",
    "#....#...........#....#",
    "#.####.##.###.##.####.#",
    "#......#.......#......#",
    "#.##.#...#.#.#...#.##.#",
    "#....###.#...#.###....#",
    "###.#....##.##....#.###",
    "#...#.##.......##.#...#",
    "#.#...#..#.#.#..#...#.#",
    "#o##.#..##...##..#.##o#",
    "#.##.#.###.#.###.#.##.#",
    "#..........#..........#",
    "#######################",
)

# Configuracao de cada nivel. Quanto menor o "enemy_interval",
# mais rapidos sao os inimigos.
LEVELS = {
    "facil": {
        "name": "Facil",
        "layout": EASY_LAYOUT,
        "enemy_starts": ((13, 13), (13, 1), (1, 13)),
        "enemy_interval": 0.24,
    },
    "medio": {
        "name": "Medio",
        "layout": MEDIUM_LAYOUT,
        "enemy_starts": ((17, 17), (17, 1), (1, 17)),
        "enemy_interval": 0.19,
    },
    "dificil": {
        "name": "Dificil",
        "layout": HARD_LAYOUT,
        "enemy_starts": ((21, 17), (21, 1), (1, 17)),
        "enemy_interval": 0.15,
    },
}

BACKGROUND = (12, 16, 34)
WALL_COLOR = (45, 80, 190)
DOT_COLOR = (255, 225, 175)
PLAYER_COLOR = (40, 220, 205)
ENEMY_COLORS = ((245, 90, 100), (255, 160, 70), (190, 110, 235))
POWER_COLOR = (255, 220, 75)
TEXT_COLOR = (245, 245, 255)


def create_maze(layout):
    """Cria uma matriz mutavel a partir do desenho do labirinto."""
    return [list(row) for row in layout]


def get_screen_size(layout):
    """Calcula o tamanho da janela de acordo com o labirinto."""
    width = len(layout[0]) * TILE_SIZE
    height = len(layout) * TILE_SIZE + HUD_HEIGHT
    return width, height


def can_move(maze, position):
    """Retorna True quando a posicao esta dentro do labirinto e nao e parede."""
    x = int(position.x)
    y = int(position.y)
    return 0 <= y < len(maze) and 0 <= x < len(maze[0]) and maze[y][x] != "#"


def draw_game(screen, maze, player, enemies, score, lives, frightened,
              level_name, message=""):
    """Desenha o labirinto e os personagens na janela do pygame."""
    screen.fill(BACKGROUND)
    screen_width, screen_height = screen.get_size()

    for y, row in enumerate(maze):
        for x, tile in enumerate(row):
            center = (
                x * TILE_SIZE + TILE_SIZE // 2,
                y * TILE_SIZE + TILE_SIZE // 2,
            )
            if tile == "#":
                rect = pygame.Rect(
                    x * TILE_SIZE,
                    y * TILE_SIZE,
                    TILE_SIZE,
                    TILE_SIZE,
                )
                pygame.draw.rect(screen, WALL_COLOR, rect, border_radius=6)
            elif tile == ".":
                pygame.draw.circle(screen, DOT_COLOR, center, 3)
            elif tile == "o":
                pygame.draw.circle(screen, POWER_COLOR, center, 8)

    player_center = (
        int(player.x * TILE_SIZE + TILE_SIZE / 2),
        int(player.y * TILE_SIZE + TILE_SIZE / 2),
    )
    pygame.draw.circle(screen, PLAYER_COLOR, player_center, TILE_SIZE // 2 - 4)
    pygame.draw.circle(
        screen,
        BACKGROUND,
        (player_center[0] + 5, player_center[1] - 6),
        3,
    )

    for enemy in enemies:
        position = enemy["position"]
        center = (
            int(position.x * TILE_SIZE + TILE_SIZE / 2),
            int(position.y * TILE_SIZE + TILE_SIZE / 2),
        )
        color = (75, 120, 255) if frightened else enemy["color"]
        pygame.draw.circle(screen, color, center, TILE_SIZE // 2 - 4)
        pygame.draw.circle(screen, TEXT_COLOR, (center[0] - 4, center[1] - 2), 3)
        pygame.draw.circle(screen, TEXT_COLOR, (center[0] + 4, center[1] - 2), 3)

    font = pygame.font.Font(None, 28)
    hud_y = len(maze) * TILE_SIZE + 12
    score_text = font.render("Pontos: {}".format(score), True, TEXT_COLOR)
    lives_text = font.render("Vidas: {}".format(lives), True, TEXT_COLOR)
    level_text = font.render("Nivel: {}".format(level_name), True, TEXT_COLOR)
    keys_text = pygame.font.Font(None, 22).render(
        "1 - Facil   2 - Medio   3 - Dificil", True, DOT_COLOR
    )
    screen.blit(score_text, (12, hud_y))
    screen.blit(lives_text, (screen_width - lives_text.get_width() - 12, hud_y))
    screen.blit(level_text, level_text.get_rect(midtop=(screen_width // 2, hud_y)))
    screen.blit(keys_text, keys_text.get_rect(midtop=(screen_width // 2, hud_y + 26)))

    if message:
        overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))
        large_font = pygame.font.Font(None, 48)
        message_text = large_font.render(message, True, TEXT_COLOR)
        hint_text = font.render("Pressione R para jogar novamente", True, TEXT_COLOR)
        screen.blit(
            message_text,
            message_text.get_rect(center=(screen_width // 2, screen_height // 2 - 20)),
        )
        screen.blit(
            hint_text,
            hint_text.get_rect(center=(screen_width // 2, screen_height // 2 + 25)),
        )

    pygame.display.flip()