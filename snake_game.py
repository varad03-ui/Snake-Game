"""Simple Snake game in pure Python.

Controls:
- Arrow keys or WASD to move
- R to restart after game over
"""

from __future__ import annotations

import random
import tkinter as tk


CELL = 24
GRID = 20
TOP_BAR = 64
WIDTH = CELL * GRID
HEIGHT = TOP_BAR + CELL * GRID
TICK_MS = 120


class SnakeGame:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Snake Game")
        self.root.resizable(False, False)
        self.root.configure(bg="#0f1724")

        self.canvas = tk.Canvas(
            self.root,
            width=WIDTH,
            height=HEIGHT,
            bg="#0f1724",
            highlightthickness=0,
        )
        self.canvas.pack()
        self.canvas.focus_set()

        self.root.bind("<Up>", lambda e: self.change_direction(0, -1))
        self.root.bind("<Down>", lambda e: self.change_direction(0, 1))
        self.root.bind("<Left>", lambda e: self.change_direction(-1, 0))
        self.root.bind("<Right>", lambda e: self.change_direction(1, 0))
        self.root.bind("w", lambda e: self.change_direction(0, -1))
        self.root.bind("s", lambda e: self.change_direction(0, 1))
        self.root.bind("a", lambda e: self.change_direction(-1, 0))
        self.root.bind("d", lambda e: self.change_direction(1, 0))
        self.root.bind("r", self.restart)
        self.root.bind("R", self.restart)

        self.reset()
        self.loop()
        self.root.mainloop()

    def reset(self) -> None:
        self.snake = [(GRID // 2, GRID // 2), (GRID // 2 - 1, GRID // 2), (GRID // 2 - 2, GRID // 2)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.game_over = False
        self.spawn_food()
        self.draw()

    def spawn_food(self) -> None:
        open_cells = [
            (x, y)
            for x in range(GRID)
            for y in range(GRID)
            if (x, y) not in self.snake
        ]
        self.food = random.choice(open_cells) if open_cells else None

    def change_direction(self, dx: int, dy: int) -> None:
        if self.game_over:
            return

        cur_dx, cur_dy = self.direction
        if (dx, dy) == (-cur_dx, -cur_dy):
            return
        self.next_direction = (dx, dy)

    def restart(self, event=None) -> None:
        self.reset()

    def step(self) -> None:
        self.direction = self.next_direction
        dx, dy = self.direction
        head_x, head_y = self.snake[0]
        new_head = (head_x + dx, head_y + dy)
        will_grow = self.food is not None and new_head == self.food
        body_to_check = self.snake if will_grow else self.snake[:-1]

        if (
            new_head[0] < 0
            or new_head[0] >= GRID
            or new_head[1] < 0
            or new_head[1] >= GRID
            or new_head in body_to_check
        ):
            self.game_over = True
            return

        self.snake.insert(0, new_head)

        if will_grow:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()

    def loop(self) -> None:
        if not self.game_over:
            self.step()
        self.draw()
        self.root.after(TICK_MS, self.loop)

    def cell_rect(self, x: int, y: int) -> tuple[int, int, int, int]:
        left = x * CELL
        top = TOP_BAR + y * CELL
        return left, top, left + CELL, top + CELL

    def draw_cell(self, x: int, y: int, fill: str) -> None:
        x1, y1, x2, y2 = self.cell_rect(x, y)
        self.canvas.create_rectangle(
            x1 + 1,
            y1 + 1,
            x2 - 1,
            y2 - 1,
            fill=fill,
            outline="",
        )

    def draw(self) -> None:
        self.canvas.delete("all")

        self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#0f1724", outline="")
        self.canvas.create_rectangle(0, 0, WIDTH, TOP_BAR, fill="#111c2f", outline="")
        self.canvas.create_text(
            16,
            18,
            anchor="w",
            text=f"Score: {self.score}",
            fill="#f4f7ff",
            font=("Arial", 16, "bold"),
        )
        self.canvas.create_text(
            16,
            42,
            anchor="w",
            text="Arrow keys or WASD to move",
            fill="#a9b8d6",
            font=("Arial", 11),
        )

        for x in range(GRID):
            for y in range(GRID):
                x1, y1, x2, y2 = self.cell_rect(x, y)
                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    outline="#162235",
                    fill="#101a2a",
                    width=1,
                )

        if self.food is not None:
            self.draw_cell(*self.food, fill="#ff5c5c")

        for index, (x, y) in enumerate(self.snake):
            fill = "#8cff9b" if index == 0 else "#4bcf78"
            self.draw_cell(x, y, fill=fill)

        if self.game_over:
            self.canvas.create_rectangle(
                60,
                HEIGHT // 2 - 70,
                WIDTH - 60,
                HEIGHT // 2 + 70,
                fill="#10182a",
                outline="#3a4760",
                width=2,
            )
            self.canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2 - 18,
                text="Game Over",
                fill="#ffffff",
                font=("Arial", 24, "bold"),
            )
            self.canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2 + 20,
                text=f"Score: {self.score}",
                fill="#dce5ff",
                font=("Arial", 16, "bold"),
            )
            self.canvas.create_text(
                WIDTH // 2,
                HEIGHT // 2 + 50,
                text="Press R to restart",
                fill="#a9b8d6",
                font=("Arial", 11),
            )


if __name__ == "__main__":
    SnakeGame()
