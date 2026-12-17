import tkinter as tk


def category(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BMI")
        self.geometry("360x320")
        self.resizable(False, False)
        self.configure(bg="#f4f7fb")
        self.height = self._row("Height (cm)")
        self.weight = self._row("Weight (kg)")
        self.target = self._row("Target weight (kg)")
        tk.Button(self, text="Calculate", command=self.calc, bg="#2f6fed", fg="white", relief="flat", padx=12, pady=6).pack(pady=8)
        self.result = tk.Label(self, text="", bg="#f4f7fb", fg="#1c2430", font=("Segoe UI", 14), justify="center")
        self.result.pack(pady=8)

    def _row(self, label):
        frame = tk.Frame(self, bg="#f4f7fb")
        frame.pack(fill="x", padx=20, pady=6)
        tk.Label(frame, text=label, bg="#f4f7fb", fg="#334", width=18, anchor="w").pack(side="left")
        entry = tk.Entry(frame, font=("Segoe UI", 12), bg="white", relief="solid")
        entry.pack(side="left", fill="x", expand=True, ipady=3)
        return entry

    def calc(self):
        try:
            height = float(self.height.get()) / 100
            weight = float(self.weight.get())
            target = float(self.target.get())
        except ValueError:
            self.result.config(text="Enter numbers only")
            return
        if height <= 0:
            self.result.config(text="Height must be more than 0")
            return
        bmi = weight / (height * height)
        gap = weight - target
        direction = "above" if gap > 0 else "below"
        self.result.config(text=f"BMI {bmi:.1f}\n{category(bmi)}\n{abs(gap):.1f} kg {direction} target")


if __name__ == "__main__":
    App().mainloop()
