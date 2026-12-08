import tkinter as tk
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).with_name("countdowns.txt")


def load_events():
    if not FILE.exists():
        return []
    events = []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        if "|" not in line:
            continue
        name, stamp = line.split("|", 1)
        try:
            when = datetime.strptime(stamp.strip(), "%Y-%m-%d")
        except ValueError:
            continue
        events.append((name.strip(), when))
    return events


def save_events(events):
    lines = [f"{name}|{when.strftime('%Y-%m-%d')}" for name, when in events]
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Countdown")
        self.geometry("460x420")
        self.minsize(360, 320)
        self.configure(bg="#1e1e1e")
        self.events = load_events()

        form = tk.Frame(self, bg="#1e1e1e")
        form.pack(fill="x", padx=12, pady=12)
        self.name_entry = self._entry(form)
        self.name_entry.pack(side="left", fill="x", expand=True)
        self.date_entry = self._entry(form, 14)
        self.date_entry.pack(side="left", padx=8)
        self.date_entry.insert(0, "YYYY-MM-DD")
        self._button(form, "Add", self.add_event).pack(side="left")

        self.listbox = tk.Listbox(
            self, font=("Segoe UI", 12), activestyle="none",
            bg="#252526", fg="#f2f2f2",
            selectbackground="#3d5a80", selectforeground="#ffffff",
            highlightthickness=0, relief="flat",
        )
        self.listbox.pack(fill="both", expand=True, padx=12, pady=(0, 8))

        bottom = tk.Frame(self, bg="#1e1e1e")
        bottom.pack(fill="x", padx=12, pady=(0, 12))
        self._button(bottom, "Delete", self.delete_event).pack(side="left")
        self.hint = tk.Label(bottom, text="", bg="#1e1e1e", fg="#aaaaaa")
        self.hint.pack(side="right")

        self.refresh()
        self.tick()

    def _entry(self, parent, width=None):
        options = dict(
            font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2",
            insertbackground="#f2f2f2", relief="flat",
        )
        if width:
            options["width"] = width
        return tk.Entry(parent, **options)

    def _button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command, width=8,
            bg="#333333", fg="#f2f2f2",
            activebackground="#4a4a4a", activeforeground="#ffffff",
            relief="flat", padx=6, pady=4,
        )

    def add_event(self):
        name = self.name_entry.get().strip()
        raw = self.date_entry.get().strip()
        if not name:
            self.hint.config(text="Need a name")
            return
        try:
            when = datetime.strptime(raw, "%Y-%m-%d")
        except ValueError:
            self.hint.config(text="Use YYYY-MM-DD")
            return
        self.events.append((name, when))
        self.events.sort(key=lambda item: item[1])
        self.name_entry.delete(0, "end")
        self.hint.config(text="")
        self.refresh()

    def delete_event(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        del self.events[pick[0]]
        self.refresh()

    def refresh(self):
        self.listbox.delete(0, "end")
        now = datetime.now()
        for name, when in self.events:
            end = when.replace(hour=23, minute=59, second=59)
            left = end - now
            if left.total_seconds() <= 0:
                label = f"{name}  —  passed"
            else:
                days = left.days
                hours, rem = divmod(left.seconds, 3600)
                minutes = rem // 60
                label = f"{name}  —  {days}d {hours}h {minutes}m"
            self.listbox.insert("end", label)
        save_events(self.events)

    def tick(self):
        self.refresh()
        self.after(30000, self.tick)


if __name__ == "__main__":
    App().mainloop()
