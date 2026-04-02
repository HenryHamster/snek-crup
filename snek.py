import curses
from collections import deque
from typing import Optional

class SnakeGame:
    def __init__(self, width: int, height: int):
        """
        Game should be initialized according to width
        and height. The game is played using wasd keys.

        The initial state should be:
        - Snake of length 3
        - Snake moving right
        - Snake in the center
        """
        self.layout = [[" " for _ in range(width)] for _ in range(height)]
        self.layout[height // 2][width // 2 - 1] = "O"
        self.layout[height // 2][width // 2] = "O"
        self.layout[height // 2][width // 2 + 1] = "O"
        self.snake = deque() #Pop gets the tail, append gets the head
        self.snake.append((height // 2, width // 2 - 1))
        self.snake.append((height // 2, width // 2))
        self.snake.append((height // 2, width // 2 + 1))
        self.game_over = False


    def grid(self) -> list[list[str]]:
        """
        Handles the display of the grid
        Should return a 2D list of characters
        """
        return self.layout

    def set_direction(self, key_input: Optional[str]):
        """
        Set the direction.
        Assume input will either be w, a, s, d, or None
        """
        vector = (0,0)
        if key_input == "w":
            vector = (-1, 0)
        elif key_input == "a":
            vector = (0, -1)
        elif key_input == "s":
            vector = (1, 0)
        elif key_input == "d":
            vector = (0, 1)
        snake_head =  self.snake[-1]
        newHead = (snake_head[0] + vector[0], snake_head[1] + vector[1])
        if self.validPos(newHead):
            self.snake.append(newHead)
            self.layout[newHead[0]][newHead[1]] = "O"
        else:
            print("Game over!")
            self.game_over = True
            return
        #Remove and update tail
        self.layout[self.snake[0][0]][self.snake[0][1]] = " "
        self.snake.popleft()


    def validPos(self, position):
        return 0 <= position[0] < len(self.layout) and 0 <= position[1] < len(self.layout[0]) and self.layout[position[0]][position[1]] != "O"

    def do_step(self) -> bool:
        """
        Performs a single step during 1 tick
        Return False if the game should end
        """
        return True


def game_loop(stdscr):
    """
    Main game loop that manages game setup and execution.
    """
    game = SnakeGame(25, 15)

    # Game setup
    curses.curs_set(0)
    stdscr.nodelay(1)
    stdscr.timeout(400)

    # Game loop
    while True:
        key = stdscr.getch()
        key = chr(key) if 0 <= key < 256 else None

        game.set_direction(key)
        if not game.do_step():
            print("Game over!")
            return

        stdscr.clear()

        # Draw grid
        for y, row in enumerate(game.grid()):
            for x, char in enumerate(row):
                stdscr.addch(y, x, ord(str(char)))

        # Refresh screen
        stdscr.refresh()


if __name__ == "__main__":
    curses.wrapper(game_loop)
