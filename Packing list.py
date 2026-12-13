import tkinter as tk
from pathlib import Path

FILE = Path(__file__).with_name("packing.txt")


def load_trips():
    trips = []
    if not FILE.exists():
        return trips
    name, items = None, []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            if name is not None:
                trips.append((name, items))
            name, items = line[2:], []
        elif "|" in line and name is not None:
            flag, text = line.split("|", 1)
            items.append((flag == "x", text))
    if name is not None:
        trips.append((name, items))
    return trips


def save_trips(trips):
    lines = []
    for name, items in trips:
        lines.append("# " + name)
        for done, text in items:
            lines.append(("x" if done else " ") + "|" + text)
    FILE.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Packing")
        self.geometry("460x480")
        self.minsize(360, 380)
        self.configure(bg="#1e1e1e")
        self.trips = load_trips() or [("Trip", [])]
        self.index = 0

        top = tk.Frame(self, bg="#1e1e1e")
        top.pack(fill="x", padx=12, pady=12)
        self.trip_name = tk.Entry(top, font=("Segoe UI", 13), bg="#2b2b2b", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat")
        self.trip_name.pack(side="left", fill="x", expand=True, ipady=3)
        self._button(top, "Rename", self.rename_trip).pack(side="left", padx=6)

        switch = tk.Frame(self, bg="#1e1e1e")
        switch.pack(fill="x", padx=12)
        self._button(switch, "Previous", self.previous_trip).pack(side="left")
        self._button(switch, "Next", self.next_trip).pack(side="left", padx=6)
        self.which = tk.Label(switch, text="", bg="#1e1e1e", fg="#aaaaaa")
        self.which.pack(side="right")

        add = tk.Frame(self, bg="#1e1e1e")
        add.pack(fill="x", padx=12, pady=8)
        self.item_entry = tk.Entry(add, font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat")
        self.item_entry.pack(side="left", fill="x", expand=True, ipady=3)
        self.item_entry.bind("<Return>", lambda event: self.add_item())
        self._button(add, "Add", self.add_item).pack(side="left", padx=(8, 0))

        self.listbox = tk.Listbox(self, font=("Segoe UI", 12), activestyle="none", bg="#252526", fg="#f2f2f2", selectbackground="#3d5a80", selectforeground="#ffffff", highlightthickness=0, relief="flat")
        self.listbox.pack(fill="both", expand=True, padx=12)
        self.listbox.bind("<Double-Button-1>", lambda event: self.toggle_item())

        bottom = tk.Frame(self, bg="#1e1e1e")
        bottom.pack(fill="x", padx=12, pady=12)
        self._button(bottom, "Packed", self.toggle_item).pack(side="left")
        self._button(bottom, "Delete", self.delete_item).pack(side="left", padx=6)
        self._button(bottom, "New trip", self.new_trip).pack(side="right")
        self.show_trip()

    def _button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command, bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a", activeforeground="#ffffff", relief="flat", padx=8, pady=4)

    def items(self):
        return self.trips[self.index][1]

    def show_trip(self):
        name, _ = self.trips[self.index]
        self.trip_name.delete(0, "end")
        self.trip_name.insert(0, name)
        self.which.config(text=f"{self.index + 1} of {len(self.trips)}")
        self.listbox.delete(0, "end")
        for done, text in self.items():
            self.listbox.insert("end", ("✓  " if done else "○  ") + text)
            self.listbox.itemconfig("end", fg="#8d8d8d" if done else "#f2f2f2")
        save_trips(self.trips)

    def rename_trip(self):
        _, items = self.trips[self.index]
        self.trips[self.index] = (self.trip_name.get().strip() or "Trip", items)
        self.show_trip()

    def previous_trip(self):
        self.rename_trip()
        self.index = (self.index - 1) % len(self.trips)
        self.show_trip()

    def next_trip(self):
        self.rename_trip()
        self.index = (self.index + 1) % len(self.trips)
        self.show_trip()

    def add_item(self):
        text = self.item_entry.get().strip()
        if not text:
            return
        self.items().append((False, text))
        self.item_entry.delete(0, "end")
        self.show_trip()

    def toggle_item(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        done, text = self.items()[pick[0]]
        self.items()[pick[0]] = (not done, text)
        self.show_trip()
        self.listbox.selection_set(pick[0])

    def delete_item(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        del self.items()[pick[0]]
        self.show_trip()

    def new_trip(self):
        self.trips.append(("New trip", [(False, text) for _, text in self.items()]))
        self.index = len(self.trips) - 1
        self.show_trip()


if __name__ == "__main__":
    App().mainloop()
