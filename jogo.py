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