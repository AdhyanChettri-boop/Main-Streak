import tkinter as tk
from datetime import datetime, timedelta, timezone


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Time zones")
        self.geometry("420x360")
        self.configure(bg="#e8f3fb")
        tk.Label(self, text="Your time", bg="#e8f3fb", fg="#355", font=("Segoe UI", 12)).pack(pady=(16, 0))
        self.local = tk.Label(self, text="", bg="#e8f3fb", fg="#123", font=("Segoe UI", 28))
        self.local.pack()
        self.cities = [self._city(name, offset) for name, offset in (("London", 0), ("New York", -5), ("Tokyo", 9))]
        self.tick()

    def _city(self, name, offset):
        frame = tk.Frame(self, bg="white")
        frame.pack(fill="x", padx=16, pady=6)
        city = tk.Entry(frame, width=14, font=("Segoe UI", 12))
        city.insert(0, name)
        city.pack(side="left", padx=8, pady=8)
        tk.Label(frame, text="hours from UTC", bg="white", fg="#567").pack(side="left")
        spin = tk.Spinbox(frame, from_=-12, to=14, width=4, font=("Segoe UI", 12))
        spin.delete(0, "end")
        spin.insert(0, str(offset))
        spin.pack(side="left", padx=8)
        clock = tk.Label(frame, text="", bg="white", fg="#123", font=("Segoe UI", 16), width=8)
        clock.pack(side="right", padx=8)
        return spin, clock

    def tick(self):
        self.local.config(text=datetime.now().astimezone().strftime("%H:%M:%S"))
        utc = datetime.now(timezone.utc)
        for spin, clock in self.cities:
            try:
                hours = float(spin.get())
            except ValueError:
                hours = 0
            clock.config(text=(utc + timedelta(hours=hours)).strftime("%H:%M"))
        self.after(1000, self.tick)


if __name__ == "__main__":
    App().mainloop()
