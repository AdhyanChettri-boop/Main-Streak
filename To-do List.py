import tkinter as tk
from pathlib import Path

FILE = Path(__file__).with_name("todos.txt")


def load_tasks():
    if not FILE.exists():
        return []
    tasks = []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("[x] "):
            tasks.append((True, line[4:]))
        elif line.startswith("[ ] "):
            tasks.append((False, line[4:]))
    return tasks


def save_tasks(tasks):
    lines = []
    for done, text in tasks:
        lines.append(("[x] " if done else "[ ] ") + text)
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("To-do")
        self.geometry("420x480")
        self.minsize(320, 360)
        self.tasks = load_tasks()

        top = tk.Frame(self)
        top.pack(fill="x", padx=12, pady=12)
        self.entry = tk.Entry(top, font=("Segoe UI", 12))
        self.entry.pack(side="left", fill="x", expand=True)
        self.entry.bind("<Return>", lambda event: self.add_task())
        tk.Button(top, text="Add", width=8, command=self.add_task).pack(side="left", padx=(8, 0))

        self.listbox = tk.Listbox(
            self, font=("Segoe UI", 12), activestyle="none", selectmode="browse"
        )
        self.listbox.pack(fill="both", expand=True, padx=12, pady=(0, 8))
        self.listbox.bind("<Double-Button-1>", lambda event: self.toggle_done())

        buttons = tk.Frame(self)
        buttons.pack(fill="x", padx=12, pady=(0, 12))
        tk.Button(buttons, text="Done", command=self.toggle_done).pack(side="left")
        tk.Button(buttons, text="Delete", command=self.delete_task).pack(side="left", padx=8)
        self.status = tk.Label(buttons, text="", anchor="e")
        self.status.pack(side="right")

        self.refresh()

    def selected(self):
        pick = self.listbox.curselection()
        return pick[0] if pick else None

    def refresh(self):
        self.listbox.delete(0, "end")
        open_count = 0
        for done, text in self.tasks:
            self.listbox.insert("end", ("✓  " if done else "○  ") + text)
            if not done:
                open_count += 1
            color = "#888888" if done else "#111111"
            self.listbox.itemconfig("end", fg=color)
        left = "nothing left" if open_count == 0 else f"{open_count} left"
        self.status.config(text=left)
        save_tasks(self.tasks)

    def add_task(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.tasks.append((False, text))
        self.entry.delete(0, "end")
        self.refresh()

    def toggle_done(self):
        index = self.selected()
        if index is None:
            return
        done, text = self.tasks[index]
        self.tasks[index] = (not done, text)
        self.refresh()
        self.listbox.selection_set(index)

    def delete_task(self):
        index = self.selected()
        if index is None:
            return
        del self.tasks[index]
        self.refresh()


if __name__ == "__main__":
    App().mainloop()
