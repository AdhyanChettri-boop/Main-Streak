import tkinter as tk
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("meetings.txt")


def load():
    if not FILE.exists():
        return []
    notes = []
    for block in FILE.read_text(encoding="utf-8").split("\n===\n"):
        parts = block.split("\n---\n")
        if len(parts) == 3 and parts[0].strip():
            notes.append((parts[0].strip(), parts[1].strip(), parts[2].strip()))
    return notes


def save(notes):
    blocks = [f"{title}\n---\n{when}\n---\n{body}" for title, when, body in notes]
    FILE.write_text("\n===\n".join(blocks) + ("\n" if blocks else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Meeting notes")
        self.geometry("700x480")
        self.configure(bg="#f7f4ee")
        self.notes = load()
        left = tk.Frame(self, bg="#f7f4ee")
        left.pack(side="left", fill="y", padx=12, pady=12)
        self.search = tk.Entry(left, font=("Segoe UI", 11))
        self.search.pack(fill="x")
        self.search.bind("<KeyRelease>", lambda e: self.refresh())
        self.listbox = tk.Listbox(left, width=28, font=("Segoe UI", 11), bg="white")
        self.listbox.pack(fill="both", expand=True, pady=8)
        self.listbox.bind("<<ListboxSelect>>", lambda e: self.open_selected())
        tk.Button(left, text="Delete", command=self.delete).pack(fill="x")
        right = tk.Frame(self, bg="#f7f4ee")
        right.pack(side="left", fill="both", expand=True, padx=(0, 12), pady=12)
        self.title_entry = tk.Entry(right, font=("Segoe UI", 13))
        self.title_entry.pack(fill="x", ipady=3)
        self.date_entry = tk.Entry(right, font=("Segoe UI", 11))
        self.date_entry.pack(fill="x", pady=6, ipady=2)
        self.date_entry.insert(0, str(date.today()))
        self.body = tk.Text(right, font=("Segoe UI", 11), wrap="word", bg="white")
        self.body.pack(fill="both", expand=True, pady=(0, 8))
        tk.Button(right, text="Save note", command=self.save_note, bg="#24324a", fg="white", relief="flat", padx=10, pady=4).pack(anchor="e")
        self.refresh()

    def visible(self):
        word = self.search.get().strip().lower()
        return [(i, note) for i, note in enumerate(self.notes) if not word or word in " ".join(note).lower()]

    def refresh(self):
        self.listbox.delete(0, "end")
        for _, (title, when, _) in self.visible():
            self.listbox.insert("end", f"{when}  {title}")

    def open_selected(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        _, (title, when, body) = self.visible()[pick[0]]
        self.title_entry.delete(0, "end")
        self.title_entry.insert(0, title)
        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, when)
        self.body.delete("1.0", "end")
        self.body.insert("1.0", body)

    def save_note(self):
        title = self.title_entry.get().strip()
        if not title:
            return
        note = (title, self.date_entry.get().strip(), self.body.get("1.0", "end-1c").strip())
        pick = self.listbox.curselection()
        if pick:
            self.notes[self.visible()[pick[0]][0]] = note
        else:
            self.notes.append(note)
        save(self.notes)
        self.refresh()

    def delete(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        del self.notes[self.visible()[pick[0]][0]]
        save(self.notes)
        self.title_entry.delete(0, "end")
        self.body.delete("1.0", "end")
        self.refresh()


if __name__ == "__main__":
    App().mainloop()
