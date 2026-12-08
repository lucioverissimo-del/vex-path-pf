Autor: Anna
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