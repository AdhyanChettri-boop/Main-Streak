import time
import tkinter as tk

PASSAGE = (
    "The morning train was late, so she bought a paper cup of tea "
    "and watched the platform clock. A good sentence is short, clear, "
    "and easy to type without looking back at the keys."
)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Typing test")
        self.geometry("640x360")
        self.configure(bg="#fbfbf8")
        self.started = None
        tk.Label(self, text=PASSAGE, wraplength=600, justify="left", bg="#fbfbf8", fg="#222", font=("Georgia", 14)).pack(padx=16, pady=16)
        self.box = tk.Text(self, height=5, font=("Consolas", 14), wrap="word")
        self.box.pack(fill="both", expand=True, padx=16)
        self.box.bind("<KeyRelease>", lambda e: self.check())
        self.status = tk.Label(self, text="Start typing", bg="#fbfbf8", font=("Segoe UI", 13))
        self.status.pack(pady=12)

    def check(self):
        typed = self.box.get("1.0", "end-1c")
        if typed and self.started is None:
            self.started = time.time()
        mistakes = 0
        for i, ch in enumerate(typed):
            if i >= len(PASSAGE) or ch != PASSAGE[i]:
                mistakes += 1
        mistakes += max(0, len(typed) - len(PASSAGE))
        correct = max(0, len(typed) - mistakes)
        elapsed = max(time.time() - self.started, 1) if self.started else 1
        wpm = (correct / 5) / (elapsed / 60) if typed else 0
        done = "  Finished." if typed == PASSAGE else ""
        self.status.config(text=f"{wpm:.0f} words per minute    {mistakes} mistakes{done}")
        self.box.tag_remove("bad", "1.0", "end")
        self.box.tag_config("bad", background="#ffd2d2")
        for i, ch in enumerate(typed):
            if i >= len(PASSAGE) or ch != PASSAGE[i]:
                self.box.tag_add("bad", f"1.0+{i}c", f"1.0+{i+1}c")


if __name__ == "__main__":
    App().mainloop()
