import tkinter as tk
from pathlib import Path

FILE = Path(__file__).with_name("flashcards.txt")


def load_cards():
    if not FILE.exists():
        return []
    cards = []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        if "||" not in line:
            continue
        front, back = line.split("||", 1)
        cards.append((front, back))
    return cards


def save_cards(cards):
    lines = [f"{front}||{back}" for front, back in cards]
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flashcards")
        self.geometry("480x420")
        self.minsize(380, 360)
        self.configure(bg="#1e1e1e")
        self.cards = load_cards()
        self.index = 0
        self.showing_back = False
        self.right = 0
        self.wrong = 0

        form = tk.Frame(self, bg="#1e1e1e")
        form.pack(fill="x", padx=12, pady=12)
        self.front_entry = self._entry(form)
        self.front_entry.pack(fill="x", pady=(0, 6), ipady=4)
        self.back_entry = self._entry(form)
        self.back_entry.pack(fill="x", ipady=4)
        self._button(form, "Add card", self.add_card).pack(anchor="e", pady=(8, 0))

        self.card = tk.Label(
            self, text="", bg="#252526", fg="#f2f2f2",
            font=("Segoe UI", 18), wraplength=420, height=5, relief="flat",
        )
        self.card.pack(fill="both", expand=True, padx=12, pady=(0, 8))
        self.card.bind("<Button-1>", lambda event: self.flip())

        row = tk.Frame(self, bg="#1e1e1e")
        row.pack(pady=(0, 6))
        self._button(row, "Flip", self.flip).pack(side="left", padx=4)
        self._button(row, "Right", self.mark_right).pack(side="left", padx=4)
        self._button(row, "Wrong", self.mark_wrong).pack(side="left", padx=4)
        self._button(row, "Delete", self.delete_card).pack(side="left", padx=4)

        self.status = tk.Label(self, text="", bg="#1e1e1e", fg="#aaaaaa")
        self.status.pack(pady=(0, 12))
        self.show_card()

    def _entry(self, parent):
        return tk.Entry(
            parent, font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2",
            insertbackground="#f2f2f2", relief="flat",
        )

    def _button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command, width=10,
            bg="#333333", fg="#f2f2f2",
            activebackground="#4a4a4a", activeforeground="#ffffff",
            relief="flat", padx=6, pady=4,
        )

    def add_card(self):
        front = self.front_entry.get().strip()
        back = self.back_entry.get().strip()
        if not front or not back:
            self.status.config(text="Type a front and a back")
            return
        self.cards.append((front, back))
        self.index = len(self.cards) - 1
        self.showing_back = False
        self.front_entry.delete(0, "end")
        self.back_entry.delete(0, "end")
        save_cards(self.cards)
        self.show_card()

    def show_card(self):
        if not self.cards:
            self.card.config(text="No cards yet")
            self.status.config(text="Right 0    Wrong 0")
            return
        self.index %= len(self.cards)
        front, back = self.cards[self.index]
        side = "Back" if self.showing_back else "Front"
        self.card.config(text=f"{side}\n\n{back if self.showing_back else front}")
        self.status.config(
            text=f"Card {self.index + 1} of {len(self.cards)}     Right {self.right}    Wrong {self.wrong}"
        )

    def flip(self):
        if not self.cards:
            return
        self.showing_back = not self.showing_back
        self.show_card()

    def mark_right(self):
        self._mark(True)

    def mark_wrong(self):
        self._mark(False)

    def _mark(self, good):
        if not self.cards:
            return
        if good:
            self.right += 1
        else:
            self.wrong += 1
        self.index += 1
        self.showing_back = False
        self.show_card()

    def delete_card(self):
        if not self.cards:
            return
        del self.cards[self.index]
        self.showing_back = False
        save_cards(self.cards)
        self.show_card()


if __name__ == "__main__":
    App().mainloop()
