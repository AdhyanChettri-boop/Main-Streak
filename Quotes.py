import random
import tkinter as tk
from pathlib import Path

FILE = Path(__file__).with_name("quotes.txt")


def load_quotes():
    if not FILE.exists():
        return []
    return [line for line in FILE.read_text(encoding="utf-8").splitlines() if line.strip()]


def save_quotes(quotes):
    FILE.write_text("\n".join(quotes) + ("\n" if quotes else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Quotes")
        self.geometry("520x420")
        self.minsize(380, 320)
        self.configure(bg="#1e1e1e")
        self.quotes = load_quotes()
        self.card = tk.Label(self, text="", bg="#252526", fg="#f2f2f2", font=("Segoe UI", 16), wraplength=460, justify="center", height=6)
        self.card.pack(fill="both", expand=True, padx=12, pady=12)
        row = tk.Frame(self, bg="#1e1e1e")
        row.pack(pady=(0, 8))
        self._button(row, "Another", self.show_random).pack(side="left", padx=4)
        self._button(row, "Delete this", self.delete_current).pack(side="left", padx=4)
        add = tk.Frame(self, bg="#1e1e1e")
        add.pack(fill="x", padx=12, pady=(0, 12))
        self.entry = tk.Entry(add, font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat")
        self.entry.pack(side="left", fill="x", expand=True, ipady=4)
        self.entry.bind("<Return>", lambda event: self.add_quote())
        self._button(add, "Save", self.add_quote).pack(side="left", padx=(8, 0))
        self.current = None
        self.show_random()

    def _button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command, bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a", activeforeground="#ffffff", relief="flat", padx=8, pady=4)

    def show_random(self):
        if not self.quotes:
            self.current = None
            self.card.config(text="No quotes yet")
            return
        self.current = random.randrange(len(self.quotes))
        self.card.config(text=self.quotes[self.current])

    def add_quote(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.quotes.append(text)
        self.entry.delete(0, "end")
        save_quotes(self.quotes)
        self.current = len(self.quotes) - 1
        self.card.config(text=text)

    def delete_current(self):
        if self.current is None or not self.quotes:
            return
        del self.quotes[self.current]
        save_quotes(self.quotes)
        self.show_random()


if __name__ == "__main__":
    App().mainloop()
