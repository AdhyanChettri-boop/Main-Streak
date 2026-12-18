import calendar
import tkinter as tk
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("focus_history.txt")


def load():
    counts = {}
    if FILE.exists():
        for line in FILE.read_text(encoding="utf-8").splitlines():
            if " " in line:
                stamp, n = line.split()
                counts[stamp] = int(n)
    return counts


def save(counts):
    lines = [f"{stamp} {n}" for stamp, n in sorted(counts.items()) if n]
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Focus history")
        self.configure(bg="#fff8ef")
        self.counts = load()
        today = date.today()
        self.year, self.month = today.year, today.month
        bar = tk.Frame(self, bg="#fff8ef")
        bar.pack(fill="x", padx=12, pady=10)
        tk.Button(bar, text="<", command=self.prev, relief="flat", bg="#f0d8b8").pack(side="left")
        self.title_label = tk.Label(bar, text="", bg="#fff8ef", font=("Segoe UI", 14))
        self.title_label.pack(side="left", expand=True)
        tk.Button(bar, text=">", command=self.next, relief="flat", bg="#f0d8b8").pack(side="right")
        self.grid = tk.Frame(self, bg="#fff8ef")
        self.grid.pack(padx=12, pady=(0, 8))
        row = tk.Frame(self, bg="#fff8ef")
        row.pack(pady=(0, 12))
        tk.Button(row, text="Add one today", command=self.add_today, bg="#e07a3d", fg="white", relief="flat", padx=10, pady=4).pack(side="left", padx=4)
        tk.Button(row, text="Remove one today", command=self.remove_today, bg="#f0d8b8", relief="flat", padx=10, pady=4).pack(side="left", padx=4)
        self.draw()

    def stamp(self, day):
        return f"{self.year:04d}-{self.month:02d}-{day:02d}"

    def add_today(self):
        key = str(date.today())
        self.counts[key] = self.counts.get(key, 0) + 1
        save(self.counts)
        self.year, self.month = date.today().year, date.today().month
        self.draw()

    def remove_today(self):
        key = str(date.today())
        self.counts[key] = max(0, self.counts.get(key, 0) - 1)
        save(self.counts)
        self.draw()

    def prev(self):
        self.month -= 1
        if self.month == 0:
            self.month, self.year = 12, self.year - 1
        self.draw()

    def next(self):
        self.month += 1
        if self.month == 13:
            self.month, self.year = 1, self.year + 1
        self.draw()

    def draw(self):
        self.title_label.config(text=f"{calendar.month_name[self.month]} {self.year}")
        for child in self.grid.winfo_children():
            child.destroy()
        for col, name in enumerate(["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]):
            tk.Label(self.grid, text=name, bg="#fff8ef", fg="#888", width=4).grid(row=0, column=col)
        cal = calendar.Calendar(firstweekday=0)
        for row, week in enumerate(cal.monthdayscalendar(self.year, self.month), start=1):
            for col, day in enumerate(week):
                if day == 0:
                    tk.Label(self.grid, text="", bg="#fff8ef", width=4).grid(row=row, column=col, padx=2, pady=2)
                    continue
                n = self.counts.get(self.stamp(day), 0)
                shade = "#fff8ef" if n == 0 else "#f6c28b" if n < 4 else "#e07a3d"
                tk.Label(self.grid, text=f"{day}\n{n}", bg=shade, width=4, height=2, relief="solid").grid(row=row, column=col, padx=2, pady=2)


if __name__ == "__main__":
    App().mainloop()
