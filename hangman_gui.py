import tkinter as tk
import random

# ---------------- WORDS BY DIFFICULTY ----------------
words = {
    "Easy": ["apple", "chair", "table", "phone", "light"],
    "Medium": ["python", "laptop", "bottle", "window", "garden"],
    "Hard": ["developer", "algorithm", "framework", "database", "artificial"]
}

# ---------------- HANGMAN STAGES ----------------
hangman_stages = [
    """
     -----
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

# ---------------- GAME CLASS ----------------
class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game 🎮")
        self.root.geometry("500x600")
        self.root.config(bg="#1e1e2f")

        self.create_widgets()

    def create_widgets(self):
        self.title = tk.Label(self.root, text="Hangman Game", font=("Arial", 22, "bold"), bg="#1e1e2f", fg="white")
        self.title.pack(pady=10)

        self.difficulty_var = tk.StringVar(value="Easy")

        tk.Label(self.root, text="Select Difficulty:", bg="#1e1e2f", fg="white").pack()

        tk.OptionMenu(self.root, self.difficulty_var, "Easy", "Medium", "Hard").pack(pady=5)

        self.start_btn = tk.Button(self.root, text="Start Game", command=self.start_game, bg="#4CAF50", fg="white")
        self.start_btn.pack(pady=10)

        self.hangman_label = tk.Label(self.root, text="", font=("Courier", 10), bg="#1e1e2f", fg="white")
        self.hangman_label.pack()

        self.word_label = tk.Label(self.root, text="", font=("Arial", 20), bg="#1e1e2f", fg="yellow")
        self.word_label.pack(pady=10)

        self.info_label = tk.Label(self.root, text="", bg="#1e1e2f", fg="white")
        self.info_label.pack()

        self.entry = tk.Entry(self.root)
        self.entry.pack(pady=5)

        self.guess_btn = tk.Button(self.root, text="Guess", command=self.guess_letter, bg="#2196F3", fg="white")
        self.guess_btn.pack(pady=5)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 14), bg="#1e1e2f", fg="lightgreen")
        self.result_label.pack(pady=10)

        self.play_again_btn = tk.Button(self.root, text="Play Again", command=self.reset_game, bg="#FF5722", fg="white")
        self.play_again_btn.pack(pady=10)

    def start_game(self):
        difficulty = self.difficulty_var.get()
        self.word = random.choice(words[difficulty])
        self.display = ["_"] * len(self.word)
        self.used = []
        self.attempts = 6

        self.update_ui()

    def update_ui(self):
        self.word_label.config(text=" ".join(self.display))
        self.info_label.config(text=f"Used: {', '.join(self.used)} | Attempts Left: {self.attempts}")
        self.hangman_label.config(text=hangman_stages[6 - self.attempts])

    def guess_letter(self):
        guess = self.entry.get().lower()
        self.entry.delete(0, tk.END)

        if not guess.isalpha() or len(guess) != 1:
            self.result_label.config(text="Enter a valid letter!", fg="red")
            return

        if guess in self.used:
            self.result_label.config(text="Already used!", fg="orange")
            return

        self.used.append(guess)

        if guess in self.word:
            for i in range(len(self.word)):
                if self.word[i] == guess:
                    self.display[i] = guess
            self.result_label.config(text="Correct!", fg="lightgreen")
        else:
            self.attempts -= 1
            self.result_label.config(text="Wrong!", fg="red")

        self.update_ui()
        self.check_game()

    def check_game(self):
        if "_" not in self.display:
            self.result_label.config(text=f"You Won! 🎉 Word: {self.word}", fg="green")
            self.guess_btn.config(state="disabled")

        elif self.attempts == 0:
            self.result_label.config(text=f"Game Over 💀 Word: {self.word}", fg="red")
            self.guess_btn.config(state="disabled")

    def reset_game(self):
        self.guess_btn.config(state="normal")
        self.result_label.config(text="")
        self.start_game()


# ---------------- RUN APP ----------------
root = tk.Tk()
game = HangmanGame(root)
root.mainloop()