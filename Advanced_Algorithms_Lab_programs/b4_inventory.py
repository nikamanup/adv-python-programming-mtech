import tkinter as tk

SAMPLE = """Television,35,42000
Refrigerator,60,55000
Microwave,18,12000
Washing machine,55,38000
Laptop crate,25,60000
Air cooler,20,9000"""

def knapsack(items, capacity):
    """items: (name, weight, value). Returns best value and chosen items."""
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, (_, w, v) in enumerate(items, 1):
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(items[i - 1])
            c -= items[i - 1][1]
    return dp[n][capacity], chosen[::-1]

class App:
    def __init__(self, root):
        root.title("Warehouse Inventory Optimizer (0/1 Knapsack)")
        tk.Label(root, text="Items (name, weight kg, value Rs), one per line").pack()
        self.items = tk.Text(root, width=52, height=8)
        self.items.insert("1.0", SAMPLE)
        self.items.pack(padx=10)
        row = tk.Frame(root)
        row.pack(pady=6)
        tk.Label(row, text="Truck capacity (kg):").pack(side="left")
        self.cap = tk.Entry(row, width=8)
        self.cap.insert(0, "120")
        self.cap.pack(side="left")
        tk.Button(row, text="Optimize", command=self.solve).pack(side="left", padx=8)
        self.out = tk.Label(root, justify="left", font=("Courier", 11))
        self.out.pack(padx=10, pady=8)

    def solve(self):
        try:
            items = []
            for line in self.items.get("1.0", "end").strip().splitlines():
                name, w, v = line.split(",")
                items.append((name.strip(), int(w), int(v)))
            capacity = int(self.cap.get())
            if capacity < 0 or any(w <= 0 or v < 0 for _, w, v in items):
                raise ValueError
        except ValueError:
            self.out.config(text="Invalid input")
            return
        best, chosen = knapsack(items, capacity)
        lines = [f"{n:<18}{w:>4} kg  Rs {v}" for n, w, v in chosen]
        lines += ["-" * 36, f"Total weight : {sum(w for _, w, _ in chosen)} / {capacity} kg",
                  f"Total value  : Rs {best}"]
        self.out.config(text="\n".join(lines))

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
