import tkinter as tk
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("water.txt")


def load_today():
    goal = 8
    if not FILE.exists():
        return 0, goal
    lines = FILE.read_text(encoding="utf-8").splitlines()
    if len(lines) >= 3:
        try:
            goal = max(1, int(lines[2]))
        except ValueError:
            goal = 8
    if lines and lines[0] == str(date.today()) and len(lines) >= 2:
        try:
            return int(lines[1]), goal
        except ValueError:
            return 0, goal
    return 0, goal


def save_today(count, goal):
    FILE.write_text(f"{date.today()}\n{count}\n{goal}\n", encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Water")
        self.geometry("320x360")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")
        self.count, self.goal = load_today()
        self.glasses = tk.Label(self, text="", bg="#1e1e1e", fg="#7eb6d9", font=("Segoe UI", 28), wraplength=280, justify="center")
        self.glasses.pack(pady=(28, 8))
        self.status = tk.Label(self, text="", bg="#1e1e1e", fg="#f2f2f2", font=("Segoe UI", 16))
        self.status.pack()
        row = tk.Frame(self, bg="#1e1e1e")
        row.pack(pady=20)
        self._button(row, "Drink", self.drink).pack(side="left", padx=4)
        self._button(row, "Undo", self.undo).pack(side="left", padx=4)
        goal_row = tk.Frame(self, bg="#1e1e1e")
        goal_row.pack()
        tk.Label(goal_row, text="Daily goal", bg="#1e1e1e", fg="#aaaaaa").pack(side="left")
        self.goal_entry = tk.Entry(goal_row, width=4, font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat", justify="center")
        self.goal_entry.pack(side="left", padx=8, ipady=2)
        self.goal_entry.insert(0, str(self.goal))
        self._button(goal_row, "Set", self.set_goal).pack(side="left")
        self.paint()

    def _button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command, bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a", activeforeground="#ffffff", relief="flat", padx=10, pady=6)

    def paint(self):
        shown = min(self.count, 16)
        self.glasses.config(text=" ".join(["●"] * shown) if shown else "○")
        extra = "" if self.count <= self.goal else "  past the goal"
        self.status.config(text=f"{self.count} of {self.goal}{extra}")
        save_today(self.count, self.goal)

    def drink(self):
        self.count += 1
        self.paint()

    def undo(self):
        if self.count:
            self.count -= 1
            self.paint()

    def set_goal(self):
        try:
            goal = int(self.goal_entry.get().strip())
        except ValueError:
            return
        if goal >= 1:
            self.goal = goal
            self.paint()


if __name__ == "__main__":
    App().mainloop()
