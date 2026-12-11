import tkinter as tk
from datetime import datetime, timedelta
from pathlib import Path

FILE = Path(__file__).with_name("journal.txt")


def load_pages():
    pages = {}
    if not FILE.exists():
        return pages
    for chunk in FILE.read_text(encoding="utf-8").split("\n--- "):
        chunk = chunk.strip()
        if chunk.startswith("--- "):
            chunk = chunk[4:]
        stamp, _, body = chunk.partition("\n")
        if len(stamp.strip()) == 10:
            pages[stamp.strip()] = body
    return pages


def save_pages(pages):
    parts = []
    for stamp in sorted(pages):
        if pages[stamp].strip():
            parts.append(f"--- {stamp}\n{pages[stamp].rstrip()}\n")
    FILE.write_text("".join(parts), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Journal")
        self.geometry("560x480")
        self.minsize(420, 360)
        self.configure(bg="#1e1e1e")
        self.pages = load_pages()
        self.current = datetime.now().date()

        bar = tk.Frame(self, bg="#1e1e1e")
        bar.pack(fill="x", padx=12, pady=12)
        self._button(bar, "Previous", self.previous_day).pack(side="left")
        self._button(bar, "Today", self.go_today).pack(side="left", padx=8)
        self._button(bar, "Next", self.next_day).pack(side="left")
        self.date_label = tk.Label(bar, text="", bg="#1e1e1e", fg="#f2f2f2", font=("Segoe UI", 14))
        self.date_label.pack(side="right")

        self.text = tk.Text(
            self, font=("Segoe UI", 12), bg="#252526", fg="#f2f2f2",
            insertbackground="#f2f2f2", relief="flat", wrap="word", padx=10, pady=10,
        )
        self.text.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.text.bind("<KeyRelease>", lambda event: self.store())
        self.show_day()

    def _button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command, width=10,
            bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a",
            activeforeground="#ffffff", relief="flat", padx=6, pady=4,
        )

    def stamp(self):
        return self.current.strftime("%Y-%m-%d")

    def store(self):
        self.pages[self.stamp()] = self.text.get("1.0", "end-1c")
        save_pages(self.pages)

    def show_day(self):
        self.date_label.config(text=self.current.strftime("%A, %d %B %Y"))
        self.text.delete("1.0", "end")
        self.text.insert("1.0", self.pages.get(self.stamp(), ""))

    def shift(self, days):
        self.store()
        self.current += timedelta(days=days)
        self.show_day()

    def previous_day(self):
        self.shift(-1)

    def next_day(self):
        self.shift(1)

    def go_today(self):
        self.store()
        self.current = datetime.now().date()
        self.show_day()


if __name__ == "__main__":
    App().mainloop()
