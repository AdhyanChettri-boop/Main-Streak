import tkinter as tk
from pathlib import Path

FILE = Path(__file__).with_name("recipes.txt")


def load_recipes():
    if not FILE.exists():
        return []
    recipes = []
    for block in FILE.read_text(encoding="utf-8").split("\n===\n"):
        parts = block.split("\n---\n")
        if len(parts) != 3:
            continue
        name, ingredients, steps = parts
        if name.strip():
            recipes.append((name.strip(), ingredients.strip(), steps.strip()))
    return recipes


def save_recipes(recipes):
    blocks = [f"{name}\n---\n{ingredients}\n---\n{steps}" for name, ingredients, steps in recipes]
    FILE.write_text("\n===\n".join(blocks) + ("\n" if blocks else ""), encoding="utf-8")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Recipes")
        self.geometry("720x520")
        self.minsize(560, 420)
        self.configure(bg="#1e1e1e")
        self.recipes = load_recipes()

        left = tk.Frame(self, bg="#1e1e1e")
        left.pack(side="left", fill="y", padx=12, pady=12)
        self.search = self._entry(left)
        self.search.pack(fill="x", ipady=3)
        self.search.bind("<KeyRelease>", lambda event: self.refresh())
        self.listbox = tk.Listbox(
            left, width=28, font=("Segoe UI", 12), activestyle="none",
            bg="#252526", fg="#f2f2f2", selectbackground="#3d5a80",
            selectforeground="#ffffff", highlightthickness=0, relief="flat",
        )
        self.listbox.pack(fill="both", expand=True, pady=8)
        self.listbox.bind("<<ListboxSelect>>", lambda event: self.show_selected())
        self._button(left, "Delete", self.delete_recipe).pack(fill="x")

        right = tk.Frame(self, bg="#1e1e1e")
        right.pack(side="left", fill="both", expand=True, padx=(0, 12), pady=12)
        self.name = self._entry(right)
        self.name.pack(fill="x", ipady=3)
        tk.Label(right, text="Ingredients", bg="#1e1e1e", fg="#aaaaaa").pack(anchor="w", pady=(8, 0))
        self.ingredients = self._text(right, 6)
        self.ingredients.pack(fill="both", expand=True)
        tk.Label(right, text="Steps", bg="#1e1e1e", fg="#aaaaaa").pack(anchor="w", pady=(8, 0))
        self.steps = self._text(right, 8)
        self.steps.pack(fill="both", expand=True, pady=(0, 8))
        self._button(right, "Save recipe", self.save_recipe).pack(anchor="e")
        self.refresh()

    def _entry(self, parent):
        return tk.Entry(parent, font=("Segoe UI", 12), bg="#2b2b2b", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat")

    def _text(self, parent, height):
        return tk.Text(parent, height=height, font=("Segoe UI", 11), bg="#252526", fg="#f2f2f2", insertbackground="#f2f2f2", relief="flat", wrap="word")

    def _button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command, bg="#333333", fg="#f2f2f2", activebackground="#4a4a4a", activeforeground="#ffffff", relief="flat", padx=8, pady=4)

    def visible(self):
        word = self.search.get().strip().lower()
        if not word:
            return list(enumerate(self.recipes))
        found = []
        for i, (name, ingredients, steps) in enumerate(self.recipes):
            if word in f"{name}\n{ingredients}\n{steps}".lower():
                found.append((i, self.recipes[i]))
        return found

    def refresh(self):
        self.listbox.delete(0, "end")
        for _, (name, _, _) in self.visible():
            self.listbox.insert("end", name)

    def show_selected(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        _, (name, ingredients, steps) = self.visible()[pick[0]]
        self.name.delete(0, "end")
        self.name.insert(0, name)
        self.ingredients.delete("1.0", "end")
        self.ingredients.insert("1.0", ingredients)
        self.steps.delete("1.0", "end")
        self.steps.insert("1.0", steps)

    def save_recipe(self):
        name = self.name.get().strip()
        if not name:
            return
        recipe = (name, self.ingredients.get("1.0", "end-1c").strip(), self.steps.get("1.0", "end-1c").strip())
        pick = self.listbox.curselection()
        if pick:
            self.recipes[self.visible()[pick[0]][0]] = recipe
        else:
            self.recipes.append(recipe)
        save_recipes(self.recipes)
        self.refresh()

    def delete_recipe(self):
        pick = self.listbox.curselection()
        if not pick:
            return
        del self.recipes[self.visible()[pick[0]][0]]
        save_recipes(self.recipes)
        self.name.delete(0, "end")
        self.ingredients.delete("1.0", "end")
        self.steps.delete("1.0", "end")
        self.refresh()


if __name__ == "__main__":
    App().mainloop()
