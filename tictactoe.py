# This is the file created by write file tool

"""A simple command-line tic-tac-toe game.

This module implements a two-player tic-tac-toe game that can be played
in the terminal.  The board is represented as a list of 9 strings, each
being either "X", "O" or a space for an empty cell.  Players take turns
entering a number from 1 to 9 to place their mark.  The game ends when
either player wins or the board is full.

The code is intentionally straightforward and uses only the Python
standard library.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

# ---------------------------------------------------------------------------
# Board representation and utilities
# ---------------------------------------------------------------------------

@dataclass
class Board:
    """Represents the tic-tac-toe board.

    The board is stored as a list of 9 strings.  Index 0 corresponds to
    the top-left cell, index 1 to the top-middle, and so on.
    """

    cells: List[str]

    def __init__(self) -> None:
        self.cells = [" " for _ in range(9)]

    def display(self) -> None:
        """Print the board to the console."""
        print("\n" + "   |   |   ")
        for i in range(3):
            row = " | ".join(self.cells[i * 3 : (i + 1) * 3])
            print(f" {row} ")
            if i < 2:
                print("---+---+---")
        print()

    def make_move(self, position: int, mark: str) -> bool:
        """Place *mark* at *position* (1-9).  Return True if successful.

        Returns False if the position is out of range or already occupied.
        """
        idx = position - 1
        if 0 <= idx < 9 and self.cells[idx] == " ":
            self.cells[idx] = mark
            return True
        return False

    def is_full(self) -> bool:
        return all(cell != " " for cell in self.cells)

    def winner(self) -> Optional[str]:
        """Return the winning mark ('X' or 'O') or None if no winner."""
        lines = [
            # Rows
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            # Columns
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            # Diagonals
            (0, 4, 8),
            (2, 4, 6),
        ]
        for a, b, c in lines:
            if self.cells[a] == self.cells[b] == self.cells[c] != " ":
                return self.cells[a]
        return None

# ---------------------------------------------------------------------------
# Game loop
# ---------------------------------------------------------------------------

def play_game() -> None:
    board = Board()
    current_player = "X"

    while True:
        board.display()
        print(f"Player {current_player}'s turn.")
        try:
            move = int(input("Enter a position (1-9): "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if not board.make_move(move, current_player):
            print("Invalid move. Try again.")
            continue

        winner = board.winner()
        if winner:
            board.display()
            print(f"Player {winner} wins!")
            break
        if board.is_full():
            board.display()
            print("It's a draw!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()
