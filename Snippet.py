import tkinter as tk
from pathlib import Path

FILE = Path(__file__).with_name("snippets.txt")


def load():
    if not FILE.exists():
        return []
    items = []
    for block in FILE.read_text(encoding="utf-8").split("\n===\n"):
        name, _, body = block.partition("\n")
        if name.strip():
            items.append((name.strip(), body))
    return items


def save(items):
    FILE.write_text("\n===\n".join(f"{name}\n{body}" for name, body in items) + ("\n" if items else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Snippets")
        self.geometry("640x460")
        self.configure(bg="#f3f4f6")
        self.items = load()
        left = tk.Frame(self, bg="#f3f4f6")
        left.pack(side="left", fill="y", padx=12, pady=12)
        self.listbox = tk.Listbox(left, width=24, font=("Segoe UI", 11))
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<<ListboxSelect>>", lambda e: self.open_selected())
        tk.Button(left, text="Delete", command=self.delete).pack(fill="x", pady=(8, 0))
        right = tk.Frame(self, bg="#f3f4f6")
        right.pack(side="left", fill="both", expand=True, padx=(0, 12), pady=12)
        self.name = tk.Entry(right, font=("Segoe UI", 12))
        self.name.pack(fill="x", ipady=3)
        self.body = tk.Text(right, font=("Consolas", 12), wrap="word")
        self.body.pack(fill="both", expand=True, pady=8)
        row = tk.Frame(right, bg="#f3f4f6")
        row.pack(fill="x")
        tk.Button(row, text="Save", command=self.save_item, bg="#111827", fg="white", relief="flat", padx=10, pady=4).pack(side="left")
        tk.Button(row, text="Copy", command=self.copy_text, bg="#2563eb", fg="white", relief="flat", padx=10, pady=4).pack(side="left", padx=8)
        self.hint = tk.Label(row, text="", bg="#f3f4f6", fg="#555")
        self.hint.pack(side="left")
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, "end")
        for name, _ in self.items:
            self.listbox.insert("end", name)

    def open_selected(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        name, body = self.items[pick[0]]
        self.name.delete(0, "end")
        self.name.insert(0, name)
        self.body.delete("1.0", "end")
        self.body.insert("1.0", body)

    def save_item(self):
        name = self.name.get().strip()
        if not name:
            return
        body = self.body.get("1.0", "end-1c")
        pick = self.listbox.curselection()
        if pick:
            self.items[pick[0]] = (name, body)
        else:
            self.items.append((name, body))
        save(self.items)
        self.refresh()
        self.hint.config(text="Saved")

    def copy_text(self):
        self.clipboard_clear()
        self.clipboard_append(self.body.get("1.0", "end-1c"))
        self.hint.config(text="Copied")

    def delete(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        del self.items[pick[0]]
        save(self.items)
        self.name.delete(0, "end")
        self.body.delete("1.0", "end")
        self.refresh()


if __name__ == "__main__":
    App().mainloop()
