"""Regras, controles e laco principal do jogo."""

import random

import pygame

from lib import (
    ENEMY_COLORS,
    LEVELS,
    can_move,
    create_maze,
    draw_game,
    get_screen_size,
)

PLAYER_START = pygame.Vector2(1, 1)
MOVE_INTERVAL = 0.13
POWER_DURATION = 7.0
LEVEL_KEYS = {
    pygame.K_1: "facil",
    pygame.K_2: "medio",
    pygame.K_3: "dificil",
}
DIRECTIONS = {
    pygame.K_UP: pygame.Vector2(0, -1),
    pygame.K_w: pygame.Vector2(0, -1),
    pygame.K_DOWN: pygame.Vector2(0, 1),
    pygame.K_s: pygame.Vector2(0, 1),
    pygame.K_LEFT: pygame.Vector2(-1, 0),
    pygame.K_a: pygame.Vector2(-1, 0),
    pygame.K_RIGHT: pygame.Vector2(1, 0),
    pygame.K_d: pygame.Vector2(1, 0),
}
def create_game_state(level_key="facil"):
    """Prepara a matriz, as posicoes e as variaveis de uma nova partida."""
    level = LEVELS[level_key]
    maze = create_maze(level["layout"])
    enemy_starts = [pygame.Vector2(start) for start in level["enemy_starts"]]
    enemies = [
        {"position": position.copy(), "color": ENEMY_COLORS[index]}
        for index, position in enumerate(enemy_starts)
    ]
     return {
        "level": level_key,
        "maze": maze,
        "player": PLAYER_START.copy(),
        "direction": pygame.Vector2(),
        "next_direction": pygame.Vector2(),
        "enemies": enemies,
        "enemy_starts": enemy_starts,
        "enemy_interval": level["enemy_interval"],
        "score": 0,
        "lives": 3,
        "powered_until": 0.0,
        "player_timer": 0.0,
        "enemy_timer": 0.0,
        "finished": False,
        "message": "",
    }