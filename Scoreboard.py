import tkinter as tk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Scoreboard")
        self.geometry("520x300")
        self.configure(bg="#102216")
        self.scores = [0, 0]
        self.names, self.labels = [], []
        top = tk.Frame(self, bg="#102216")
        top.pack(pady=8)
        tk.Label(top, text="First to", bg="#102216", fg="#d6f5c9").pack(side="left")
        self.target = tk.Spinbox(top, from_=1, to=99, width=4, font=("Segoe UI", 14))
        self.target.delete(0, "end")
        self.target.insert(0, "11")
        self.target.pack(side="left", padx=8)
        tk.Button(top, text="Reset", command=self.reset, bg="#d6f5c9", relief="flat").pack(side="left")
        board = tk.Frame(self, bg="#102216")
        board.pack(fill="both", expand=True, padx=12, pady=8)
        for i in range(2):
            self._team(board, i).pack(side="left", expand=True, fill="both", padx=8)
        self.status = tk.Label(self, text="", bg="#102216", fg="#f2d16b", font=("Segoe UI", 14))
        self.status.pack(pady=(0, 10))

    def _team(self, parent, index):
        frame = tk.Frame(parent, bg="#102216")
        name = tk.Entry(frame, font=("Segoe UI", 14), justify="center")
        name.insert(0, f"Team {index + 1}")
        name.pack(fill="x")
        self.names.append(name)
        label = tk.Label(frame, text="0", font=("Consolas", 54), bg="#102216", fg="#f4fff0")
        label.pack()
        self.labels.append(label)
        row = tk.Frame(frame, bg="#102216")
        row.pack()
        tk.Button(row, text="+", width=4, command=lambda: self.change(index, 1), bg="#2e7d32", fg="white", relief="flat").pack(side="left", padx=4)
        tk.Button(row, text="-", width=4, command=lambda: self.change(index, -1), bg="#6b2d2d", fg="white", relief="flat").pack(side="left", padx=4)
        return frame

    def change(self, index, delta):
        self.scores[index] = max(0, self.scores[index] + delta)
        self.labels[index].config(text=str(self.scores[index]))
        try:
            goal = int(self.target.get())
        except ValueError:
            goal = 11
        if self.scores[index] >= goal:
            self.status.config(text=f"{self.names[index].get().strip() or 'Team'} wins")
        else:
            self.status.config(text="")

    def reset(self):
        self.scores = [0, 0]
        for label in self.labels:
            label.config(text="0")
        self.status.config(text="")


if __name__ == "__main__":
    App().mainloop()
