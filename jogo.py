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
def collect_tile(state, now):
    """Atualiza a pontuacao e ativa o bonus encontrado na casa atual."""
    x = int(state["player"].x)
    y = int(state["player"].y)
    tile = state["maze"][y][x]

    if tile == ".":
        state["score"] += 10
        state["maze"][y][x] = " "
    elif tile == "o":
        state["score"] += 50
        state["maze"][y][x] = " "
        state["powered_until"] = now + POWER_DURATION

    if not any(tile in (".", "o") for row in state["maze"] for tile in row):
        state["finished"] = True
        state["message"] = "Labirinto completo!"
def move_player(state, now):
    """Move o jogador uma casa e recolhe o item, se houver."""
    player = state["player"]
    requested = state["next_direction"]
    target = player + requested

    if requested.length_squared() and can_move(state["maze"], target):
        state["direction"] = requested.copy()

    target = player + state["direction"]
    if can_move(state["maze"], target):
        state["player"] = target
        collect_tile(state, now)
    else:
        state["direction"] = pygame.Vector2()
def move_enemies(state, frightened):
    """Move inimigos por casas livres, perseguindo ou evitando o jogador."""
    player = state["player"]
    for enemy in state["enemies"]:
        position = enemy["position"]
        choices = [
            position + direction
            for direction in (
                pygame.Vector2(0, -1),
                pygame.Vector2(0, 1),
                pygame.Vector2(-1, 0),
                pygame.Vector2(1, 0),
            )
            if can_move(state["maze"], position + direction)
        ]
        if choices:
            distances = [(choice - player).length_squared() for choice in choices]
            best_distance = max(distances) if frightened else min(distances)
            best_choices = [
                choice for choice, distance in zip(choices, distances)
                if distance == best_distance
            ]
            enemy["position"] = random.choice(best_choices)
def resolve_collisions(state, frightened):
    """Aplica o efeito do encontro entre jogador e inimigos."""
    for index, enemy in enumerate(state["enemies"]):
        if enemy["position"] == state["player"]:
            if frightened:
                state["score"] += 200
                enemy["position"] = state["enemy_starts"][index].copy()
            else:
                state["lives"] -= 1
                if state["lives"] <= 0:
                    state["finished"] = True
                    state["message"] = "Fim de jogo!"
                else:
                    state["player"] = PLAYER_START.copy()
                    state["direction"] = pygame.Vector2()
                    state["next_direction"] = pygame.Vector2()
                    for other, start in zip(state["enemies"], state["enemy_starts"]):
                        other["position"] = start.copy()
                return
def create_screen(level_key):
    """Cria a janela no tamanho do labirinto do nivel escolhido."""
    return pygame.display.set_mode(get_screen_size(LEVELS[level_key]["layout"]))
def run_game():
    """Inicializa o pygame e executa o laco principal ate fechar a janela."""
    pygame.init()
    state = create_game_state()
    screen = create_screen(state["level"])
    pygame.display.set_caption("Labirinto - jogo de perseguicao")
    clock = pygame.time.Clock()
    running = True
    while running:
        elapsed = clock.tick(60) / 1000.0
        now = pygame.time.get_ticks() / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in LEVEL_KEYS:
                    state = create_game_state(LEVEL_KEYS[event.key])
                    screen = create_screen(state["level"])
                elif state["finished"] and event.key == pygame.K_r:
                    state = create_game_state(state["level"])
                elif event.key in DIRECTIONS and not state["finished"]:
                    state["next_direction"] = DIRECTIONS[event.key].copy()

        frightened = now < state["powered_until"]

        if running and not state["finished"]:
            state["player_timer"] += elapsed
            state["enemy_timer"] += elapsed

            while state["player_timer"] >= MOVE_INTERVAL:
                state["player_timer"] -= MOVE_INTERVAL
                move_player(state, now)
                if state["finished"]:
                    break

            if state["enemy_timer"] >= state["enemy_interval"] and not state["finished"]:
                state["enemy_timer"] = 0.0
                move_enemies(state, frightened)
                resolve_collisions(state, frightened)

        draw_game(
            screen,
            state["maze"],
            state["player"],
            state["enemies"],
            state["score"],
            state["lives"],
            frightened,
            LEVELS[state["level"]]["name"],
            state["message"],
        )

    pygame.quit()


if __name__ == "__main__":
    run_game()