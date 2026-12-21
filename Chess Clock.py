import tkinter as tk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Chess clock")
        self.geometry("520x260")
        self.configure(bg="#2c2416")
        self.left = 5 * 60
        self.right = 5 * 60
        self.active = None
        self.running = False
        board = tk.Frame(self, bg="#2c2416")
        board.pack(fill="both", expand=True, padx=16, pady=16)
        self.left_label = tk.Button(board, text="", font=("Consolas", 36), bg="#efe6d2", relief="flat", command=self.press_left)
        self.left_label.pack(side="left", expand=True, fill="both", padx=6)
        self.right_label = tk.Button(board, text="", font=("Consolas", 36), bg="#efe6d2", relief="flat", command=self.press_right)
        self.right_label.pack(side="left", expand=True, fill="both", padx=6)
        row = tk.Frame(self, bg="#2c2416")
        row.pack(pady=(0, 12))
        tk.Button(row, text="Pause", command=self.pause, bg="#efe6d2", relief="flat", padx=8).pack(side="left", padx=4)
        tk.Button(row, text="Reset 5:00", command=self.reset, bg="#efe6d2", relief="flat", padx=8).pack(side="left", padx=4)
        self.paint()
        self.tick()

    def paint(self):
        def fmt(seconds):
            return f"{max(0, seconds) // 60:02d}:{max(0, seconds) % 60:02d}"
        self.left_label.config(text=fmt(self.left), bg="#f2d16b" if self.active == "left" else "#efe6d2")
        self.right_label.config(text=fmt(self.right), bg="#f2d16b" if self.active == "right" else "#efe6d2")

    def press_left(self):
        self.running, self.active = True, "right"
        self.paint()

    def press_right(self):
        self.running, self.active = True, "left"
        self.paint()

    def pause(self):
        self.running, self.active = False, None
        self.paint()

    def reset(self):
        self.left = self.right = 5 * 60
        self.pause()

    def tick(self):
        if self.running and self.active == "left" and self.left > 0:
            self.left -= 1
        elif self.running and self.active == "right" and self.right > 0:
            self.right -= 1
        if self.left == 0 or self.right == 0:
            self.running = False
        self.paint()
        self.after(1000, self.tick)


if __name__ == "__main__":
    App().mainloop()
