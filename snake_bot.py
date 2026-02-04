#!/usr/bin/env python3
"""Snake game with AI bot using BFS pathfinding."""

import random
from collections import deque

# Game constants
WIDTH = 20
HEIGHT = 15
TARGET_SCORE = 10

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]


class SnakeGame:
    def __init__(self):
        self.reset()

    def reset(self):
        # Start snake in the middle
        start_x = WIDTH // 2
        start_y = HEIGHT // 2
        self.snake = deque([(start_x, start_y)])
        self.direction = RIGHT
        self.food = None
        self.spawn_food()
        self.game_over = False
        self.score = 1  # Snake starts with length 1

    def spawn_food(self):
        """Spawn food at a random location not occupied by the snake."""
        available = []
        snake_set = set(self.snake)
        for x in range(WIDTH):
            for y in range(HEIGHT):
                if (x, y) not in snake_set:
                    available.append((x, y))
        if available:
            self.food = random.choice(available)
        else:
            self.food = None

    def move(self, direction=None):
        """Move the snake in the given direction."""
        if self.game_over:
            return False

        if direction:
            self.direction = direction

        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Check wall collision
        if not (0 <= new_head[0] < WIDTH and 0 <= new_head[1] < HEIGHT):
            self.game_over = True
            return False

        # Check self collision (exclude tail since it will move)
        snake_body = list(self.snake)[:-1]
        if new_head in snake_body:
            self.game_over = True
            return False

        # Move snake
        self.snake.appendleft(new_head)

        # Check food collision
        if new_head == self.food:
            self.score = len(self.snake)
            self.spawn_food()
        else:
            self.snake.pop()

        return True

    def get_state(self):
        """Return current game state."""
        return {
            'snake': list(self.snake),
            'food': self.food,
            'score': len(self.snake),
            'game_over': self.game_over
        }


def bfs_pathfind(snake, food, width, height):
    """
    Use BFS to find the shortest path from snake head to food.
    Returns the first direction to take, or None if no path exists.
    """
    if food is None:
        return None

    head = snake[0]
    snake_body = set(list(snake)[1:])  # Exclude head, include tail for safety

    # BFS
    queue = deque([(head, [])])
    visited = {head}

    while queue:
        pos, path = queue.popleft()

        for direction in DIRECTIONS:
            dx, dy = direction
            new_pos = (pos[0] + dx, pos[1] + dy)

            # Check bounds
            if not (0 <= new_pos[0] < width and 0 <= new_pos[1] < height):
                continue

            # Check if already visited
            if new_pos in visited:
                continue

            # Check collision with snake body
            if new_pos in snake_body:
                continue

            new_path = path + [direction]

            # Found food
            if new_pos == food:
                return new_path[0] if new_path else None

            visited.add(new_pos)
            queue.append((new_pos, new_path))

    return None


def get_safe_direction(snake, current_direction, width, height):
    """Get any safe direction when pathfinding fails."""
    head = snake[0]
    snake_set = set(snake)

    # Try all directions, preferring current direction
    directions_to_try = [current_direction] + [d for d in DIRECTIONS if d != current_direction]

    for direction in directions_to_try:
        dx, dy = direction
        new_pos = (head[0] + dx, head[1] + dy)

        # Check bounds
        if not (0 <= new_pos[0] < width and 0 <= new_pos[1] < height):
            continue

        # Check collision with snake body (exclude tail as it will move)
        body_without_tail = set(list(snake)[:-1])
        if new_pos in body_without_tail:
            continue

        return direction

    return None


def simulated_run():
    """
    Run the snake game with an AI bot using BFS pathfinding.
    Prints 'SUCCESS_SCORE_REACHED' if score reaches 10.
    Prints 'GAME_OVER' if the bot crashes.
    """
    game = SnakeGame()

    while not game.game_over:
        # Try BFS pathfinding to food
        direction = bfs_pathfind(game.snake, game.food, WIDTH, HEIGHT)

        # If no path found, try to find any safe direction
        if direction is None:
            direction = get_safe_direction(game.snake, game.direction, WIDTH, HEIGHT)

        # If still no safe direction, game will end
        if direction is None:
            direction = game.direction

        # Make the move
        game.move(direction)

        # Check win condition
        if len(game.snake) >= TARGET_SCORE:
            print("SUCCESS_SCORE_REACHED")
            return

    print("GAME_OVER")


if __name__ == "__main__":
    simulated_run()
