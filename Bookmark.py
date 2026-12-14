import tkinter as tk
import webbrowser
from pathlib import Path

FILE = Path(__file__).with_name("bookmarks.txt")


def load_marks():
    if not FILE.exists():
        return []
    marks = []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        if "||" not in line:
            continue
        name, url = line.split("||", 1)
        marks.append((name, url))
    return marks


def save_marks(marks):
    lines = [f"{name}||{url}" for name, url in marks]
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bookmarks")
        self.geometry("520x420")
        self.minsize(400, 320)
        self.configure(bg="#1e1e1e")
        self.marks = load_marks()

        form = tk.Frame(self, bg="#1e1e1e")
        form.pack(fill="x", padx=12, pady=12)
        self.name_entry = self._entry(form)
        self.name_entry.pack(side="left", fill="x", expand=True, ipady=4)
        self.url_entry = self._entry(form, 28)
        self.url_entry.pack(side="left", padx=8, ipady=4)
        self._button(form, "Add", self.add_mark).pack(side="left")

        self.listbox = tk.Listbox(
            self, font=("Segoe UI", 12), activestyle="none",
            bg="#252526", fg="#f2f2f2",
            selectbackground="#3d5a80", selectforeground="#ffffff",
            highlightthickness=0, relief="flat",
        )
        self.listbox.pack(fill="both", expand=True, padx=12, pady=(0, 8))
        self.listbox.bind("<Double-Button-1>", lambda event: self.open_mark())

        bottom = tk.Frame(self, bg="#1e1e1e")
        bottom.pack(fill="x", padx=12, pady=(0, 12))
        self._button(bottom, "Open", self.open_mark).pack(side="left")
        self._button(bottom, "Delete", self.delete_mark).pack(side="left", padx=8)
        tk.Label(bottom, text="Double-click a row to open it", bg="#1e1e1e", fg="#aaaaaa").pack(side="right")
        self.refresh()

    def _entry(self, parent, width=None):
        options = dict(font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat")
        if width:
            options["width"] = width
        return tk.Entry(parent, **options)

    def _button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command, width=8,
            bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a",
            activeforeground="#ffffff", relief="flat", padx=6, pady=4,
        )

    def add_mark(self):
        name = self.name_entry.get().strip()
        url = self.url_entry.get().strip()
        if not name or not url:
            return
        if not url.startswith("http://") and not url.startswith("https://"):
            url = "https://" + url
        self.marks.append((name, url))
        self.name_entry.delete(0, "end")
        self.url_entry.delete(0, "end")
        self.refresh()

    def selected(self):
        pick = self.listbox.curselection()
        return pick[0] if pick else None

    def open_mark(self):
        index = self.selected()
        if index is not None:
            webbrowser.open(self.marks[index][1])

    def delete_mark(self):
        index = self.selected()
        if index is None:
            return
        del self.marks[index]
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, "end")
        for name, url in self.marks:
            self.listbox.insert("end", f"{name}    {url}")
        save_marks(self.marks)


if __name__ == "__main__":
    App().mainloop()
