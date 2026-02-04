import random
import tkinter as tk
from tkinter import ttk

MOVES = ["rock", "paper", "scissors"]


def determine_winner(player_move: str, computer_move: str) -> str:
    if player_move == computer_move:
        return "tie"
    if (
        (player_move == "rock" and computer_move == "scissors")
        or (player_move == "paper" and computer_move == "rock")
        or (player_move == "scissors" and computer_move == "paper")
    ):
        return "win"
    return "lose"


class RPSGameUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.resizable(False, False)

        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.has_played = False

        self._build_ui()

    def _build_ui(self) -> None:
        container = ttk.Frame(self.root, padding=16)
        container.grid(row=0, column=0, sticky="nsew")

        title = ttk.Label(container, text="Rock • Paper • Scissors", font=("Segoe UI", 16, "bold"))
        title.grid(row=0, column=0, columnspan=3, pady=(0, 12))

        self.result_label = ttk.Label(container, text="Make your move!", font=("Segoe UI", 12))
        self.result_label.grid(row=1, column=0, columnspan=3, pady=(0, 8))

        self.computer_label = ttk.Label(container, text="", font=("Segoe UI", 11))
        self.computer_label.grid(row=2, column=0, columnspan=3, pady=(0, 8))

        self.score_label = ttk.Label(container, text="", font=("Segoe UI", 11, "bold"))
        self.score_label.grid(row=3, column=0, columnspan=3, pady=(0, 12))

        button_frame = ttk.Frame(container)
        button_frame.grid(row=4, column=0, columnspan=3, pady=(0, 12))

        ttk.Button(button_frame, text="Rock", command=lambda: self.play_round("rock"), width=12).grid(
            row=0, column=0, padx=6
        )
        ttk.Button(button_frame, text="Paper", command=lambda: self.play_round("paper"), width=12).grid(
            row=0, column=1, padx=6
        )
        ttk.Button(button_frame, text="Scissors", command=lambda: self.play_round("scissors"), width=12).grid(
            row=0, column=2, padx=6
        )

        ttk.Button(container, text="Reset", command=self.reset_game, width=12).grid(
            row=5, column=0, columnspan=3
        )

    def play_round(self, player_move: str) -> None:
        computer_move = random.choice(MOVES)
        outcome = determine_winner(player_move, computer_move)

        if outcome == "win":
            self.wins += 1
            message = "You win!"
        elif outcome == "lose":
            self.losses += 1
            message = "You lose!"
        else:
            self.ties += 1
            message = "It’s a tie!"

        self.has_played = True
        self.result_label.config(text=message)
        self.computer_label.config(text=f"Computer chose: {computer_move}")
        self._update_score_label()

    def reset_game(self) -> None:
        self.wins = 0
        self.losses = 0
        self.ties = 0
        self.has_played = False

        self.result_label.config(text="Make your move!")
        self.computer_label.config(text="")
        self.score_label.config(text="")

    def _update_score_label(self) -> None:
        if not self.has_played:
            self.score_label.config(text="")
            return
        self.score_label.config(text=f"Score  W:{self.wins}  L:{self.losses}  T:{self.ties}")


def main() -> None:
    root = tk.Tk()
    style = ttk.Style(root)
    if "vista" in style.theme_names():
        style.theme_use("vista")
    elif "clam" in style.theme_names():
        style.theme_use("clam")

    RPSGameUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()