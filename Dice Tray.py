import random
import tkinter as tk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dice tray")
        self.geometry("420x460")
        self.configure(bg="#1f6b45")
        self.history = []
        top = tk.Frame(self, bg="#1f6b45")
        top.pack(pady=16)
        tk.Label(top, text="Sides", bg="#1f6b45", fg="white").pack(side="left")
        self.sides = tk.Spinbox(top, from_=2, to=100, width=5, font=("Segoe UI", 14))
        self.sides.delete(0, "end")
        self.sides.insert(0, "6")
        self.sides.pack(side="left", padx=8)
        tk.Label(top, text="Dice", bg="#1f6b45", fg="white").pack(side="left")
        self.count = tk.Spinbox(top, from_=1, to=12, width=5, font=("Segoe UI", 14))
        self.count.pack(side="left", padx=8)
        tk.Button(self, text="Roll", command=self.roll, font=("Segoe UI", 16), bg="#f4e4b3", relief="flat", padx=18, pady=6).pack()
        self.result = tk.Label(self, text="", bg="#1f6b45", fg="white", font=("Segoe UI", 22))
        self.result.pack(pady=12)
        self.log = tk.Listbox(self, font=("Consolas", 12), bg="#143d28", fg="#f4e4b3", relief="flat")
        self.log.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    def roll(self):
        try:
            sides, count = int(self.sides.get()), int(self.count.get())
        except ValueError:
            return
        if sides < 2 or count < 1:
            return
        rolls = [random.randint(1, sides) for _ in range(count)]
        line = f"{count}d{sides}  ->  {' '.join(map(str, rolls))}   total {sum(rolls)}"
        self.result.config(text=f"Total {sum(rolls)}")
        self.history.insert(0, line)
        self.history = self.history[:10]
        self.log.delete(0, "end")
        for item in self.history:
            self.log.insert("end", item)


if __name__ == "__main__":
    App().mainloop()
