import tkinter as tk
from datetime import date
from pathlib import Path

FILE = Path(__file__).with_name("pomodoro.txt")
WORK = 25 * 60
BREAK = 5 * 60


def load_today():
    if not FILE.exists():
        return 0
    lines = FILE.read_text(encoding="utf-8").splitlines()
    if len(lines) >= 2 and lines[0] == str(date.today()):
        try:
            return int(lines[1])
        except ValueError:
            return 0
    return 0


def save_today(count):
    FILE.write_text(f"{date.today()}\n{count}\n", encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pomodoro")
        self.geometry("360x280")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")

        self.remaining = WORK
        self.mode = "work"
        self.running = False
        self.after_id = None
        self.done_today = load_today()

        self.mode_label = tk.Label(self, text="Work", bg="#1e1e1e", fg="#aaaaaa", font=("Segoe UI", 12))
        self.mode_label.pack(pady=(28, 0))
        self.clock = tk.Label(self, text="25:00", bg="#1e1e1e", fg="#f2f2f2", font=("Segoe UI", 48))
        self.clock.pack()
        self.status = tk.Label(self, text="", bg="#1e1e1e", fg="#aaaaaa", font=("Segoe UI", 11))
        self.status.pack(pady=(0, 16))

        row = tk.Frame(self, bg="#1e1e1e")
        row.pack()
        self.start_button = self._button(row, "Start", self.toggle)
        self.start_button.pack(side="left", padx=4)
        self._button(row, "Reset", self.reset).pack(side="left", padx=4)
        self.refresh_status()

    def _button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command, width=10,
            bg="#333333", fg="#f2f2f2",
            activebackground="#4a4a4a", activeforeground="#ffffff",
            relief="flat", padx=6, pady=6,
        )

    def refresh_status(self):
        word = "session" if self.done_today == 1 else "sessions"
        self.status.config(text=f"{self.done_today} work {word} today")

    def show_time(self):
        minutes, seconds = divmod(self.remaining, 60)
        self.clock.config(text=f"{minutes:02d}:{seconds:02d}")

    def toggle(self):
        self.running = not self.running
        if self.running:
            self.start_button.config(text="Pause")
            self.after_id = self.after(1000, self.tick)
        else:
            self.start_button.config(text="Start")
            if self.after_id is not None:
                self.after_cancel(self.after_id)
                self.after_id = None

    def tick(self):
        if not self.running:
            return
        self.remaining -= 1
        self.show_time()
        if self.remaining <= 0:
            self.finish_phase()
            return
        self.after_id = self.after(1000, self.tick)

    def finish_phase(self):
        self.running = False
        self.start_button.config(text="Start")
        if self.mode == "work":
            self.done_today += 1
            save_today(self.done_today)
            self.refresh_status()
            self.mode = "break"
            self.remaining = BREAK
            self.mode_label.config(text="Break")
        else:
            self.mode = "work"
            self.remaining = WORK
            self.mode_label.config(text="Work")
        self.show_time()
        self.bell()

    def reset(self):
        self.running = False
        self.start_button.config(text="Start")
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.mode = "work"
        self.remaining = WORK
        self.mode_label.config(text="Work")
        self.show_time()


if __name__ == "__main__":
    App().mainloop()
