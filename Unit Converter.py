import tkinter as tk

LENGTH = {"m": 1, "km": 1000, "cm": 0.01, "mm": 0.001, "mi": 1609.344, "ft": 0.3048, "in": 0.0254}
WEIGHT = {"kg": 1, "g": 0.001, "lb": 0.45359237, "oz": 0.028349523125}


def to_base(kind, value, unit):
    if kind == "Temperature":
        if unit == "C":
            return value
        if unit == "F":
            return (value - 32) * 5 / 9
        return value - 273.15
    table = LENGTH if kind == "Length" else WEIGHT
    return value * table[unit]


def from_base(kind, value, unit):
    if kind == "Temperature":
        if unit == "C":
            return value
        if unit == "F":
            return value * 9 / 5 + 32
        return value + 273.15
    table = LENGTH if kind == "Length" else WEIGHT
    return value / table[unit]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Converter")
        self.geometry("420x220")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")
        self.updating = False

        self.kind = tk.StringVar(value="Length")
        kind_row = tk.Frame(self, bg="#1e1e1e")
        kind_row.pack(fill="x", padx=16, pady=(16, 8))
        for name in ("Length", "Weight", "Temperature"):
            tk.Radiobutton(
                kind_row, text=name, value=name, variable=self.kind,
                command=self.change_kind, bg="#1e1e1e", fg="#f2f2f2",
                selectcolor="#333333", activebackground="#1e1e1e",
                activeforeground="#ffffff",
            ).pack(side="left", padx=(0, 10))

        self.left_unit = tk.StringVar()
        self.right_unit = tk.StringVar()
        self.left_entry = self._box(self.left_unit, self.on_left)
        self.right_entry = self._box(self.right_unit, self.on_right)
        self.change_kind()

    def _box(self, unit_var, callback):
        row = tk.Frame(self, bg="#1e1e1e")
        row.pack(fill="x", padx=16, pady=6)
        entry = tk.Entry(
            row, font=("Segoe UI", 16), bg="#2b2b2b", fg="#f2f2f2",
            insertbackground="#f2f2f2", relief="flat",
        )
        entry.pack(side="left", fill="x", expand=True, ipady=6)
        entry.bind("<KeyRelease>", callback)
        menu = tk.OptionMenu(row, unit_var, "")
        menu.config(
            bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a",
            activeforeground="#ffffff", relief="flat", highlightthickness=0,
        )
        menu["menu"].config(bg="#2b2b2b", fg="#f2f2f2")
        menu.pack(side="left", padx=(8, 0))
        return entry

    def set_units(self, var, menu_widget, units, default):
        var.set(default)
        menu = menu_widget["menu"]
        menu.delete(0, "end")
        for unit in units:
            menu.add_command(label=unit, command=lambda u=unit, v=var: self.pick(v, u))

    def pick(self, var, unit):
        var.set(unit)
        self.on_left()

    def change_kind(self):
        kind = self.kind.get()
        if kind == "Length":
            units, a, b = list(LENGTH), "m", "ft"
        elif kind == "Weight":
            units, a, b = list(WEIGHT), "kg", "lb"
        else:
            units, a, b = ["C", "F", "K"], "C", "F"
        left_menu = self.left_entry.master.winfo_children()[1]
        right_menu = self.right_entry.master.winfo_children()[1]
        self.set_units(self.left_unit, left_menu, units, a)
        self.set_units(self.right_unit, right_menu, units, b)
        self.left_entry.delete(0, "end")
        self.right_entry.delete(0, "end")

    def convert(self, source, target, source_unit, target_unit):
        raw = source.get().strip()
        if not raw:
            target.delete(0, "end")
            return
        try:
            value = float(raw)
        except ValueError:
            return
        base = to_base(self.kind.get(), value, source_unit.get())
        result = from_base(self.kind.get(), base, target_unit.get())
        self.updating = True
        target.delete(0, "end")
        target.insert(0, f"{result:.6g}")
        self.updating = False

    def on_left(self, event=None):
        if not self.updating:
            self.convert(self.left_entry, self.right_entry, self.left_unit, self.right_unit)

    def on_right(self, event=None):
        if not self.updating:
            self.convert(self.right_entry, self.left_entry, self.right_unit, self.left_unit)


if __name__ == "__main__":
    App().mainloop()
