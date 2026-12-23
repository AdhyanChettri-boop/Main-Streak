import calendar
import tkinter as tk
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("moods.txt")
MOODS = {"Great": "#67c27a", "Okay": "#f2d16b", "Low": "#e07a7a", "Tired": "#8e9aaf", "Busy": "#7aa2e3"}


def load():
    data = {}
    if FILE.exists():
        for line in FILE.read_text(encoding="utf-8").splitlines():
            if "|" not in line:
                continue
            stamp, rest = line.split("|", 1)
            mood, _, note = rest.partition("|")
            data[stamp] = (mood, note)
    return data


def save(data):
    lines = [f"{stamp}|{mood}|{note}" for stamp, (mood, note) in sorted(data.items())]
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Mood log")
        self.geometry("460x520")
        self.configure(bg="#f6f3fb")
        self.data = load()
        today = date.today()
        self.year, self.month = today.year, today.month
        self.mood = tk.StringVar(value="Okay")
        bar = tk.Frame(self, bg="#f6f3fb")
        bar.pack(fill="x", padx=12, pady=8)
        tk.Button(bar, text="<", command=self.prev).pack(side="left")
        self.heading = tk.Label(bar, text="", bg="#f6f3fb", font=("Segoe UI", 14))
        self.heading.pack(side="left", expand=True)
        tk.Button(bar, text=">", command=self.next).pack(side="right")
        self.grid = tk.Frame(self, bg="#f6f3fb")
        self.grid.pack()
        form = tk.Frame(self, bg="#f6f3fb")
        form.pack(fill="x", padx=12, pady=10)
        for name in MOODS:
            tk.Radiobutton(form, text=name, value=name, variable=self.mood, bg="#f6f3fb").pack(side="left")
        self.note = tk.Entry(self, font=("Segoe UI", 12))
        self.note.pack(fill="x", padx=12, ipady=3)
        tk.Button(self, text="Save today", command=self.save_today, bg="#6b5b95", fg="white", relief="flat", padx=10, pady=4).pack(pady=8)
        self.detail = tk.Label(self, text="", bg="#f6f3fb", wraplength=420)
        self.detail.pack()
        self.draw()

    def key(self, day):
        return f"{self.year:04d}-{self.month:02d}-{day:02d}"

    def save_today(self):
        self.data[str(date.today())] = (self.mood.get(), self.note.get().strip())
        save(self.data)
        self.year, self.month = date.today().year, date.today().month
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

    def show_day(self, day):
        mood, note = self.data.get(self.key(day), ("", ""))
        self.detail.config(text=f"{self.key(day)}  {mood}  {note}".strip())

    def draw(self):
        self.heading.config(text=f"{calendar.month_name[self.month]} {self.year}")
        for child in self.grid.winfo_children():
            child.destroy()
        for row, week in enumerate(calendar.Calendar(firstweekday=0).monthdayscalendar(self.year, self.month)):
            for col, day in enumerate(week):
                if not day:
                    continue
                mood = self.data.get(self.key(day), ("", ""))[0]
                tk.Button(self.grid, text=str(day), width=4, bg=MOODS.get(mood, "white"), relief="solid", command=lambda d=day: self.show_day(d)).grid(row=row, column=col, padx=2, pady=2)


if __name__ == "__main__":
    App().mainloop()
