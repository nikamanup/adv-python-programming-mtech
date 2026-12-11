# Warehouse Inventory Optimizer using the 0/1 Knapsack problem - tkinter GUI
#
# * Keep a list of warehouse items (name, weight in kg, value, quantity).
# * Enter the truck's weight capacity.
# * Dynamic Programming picks the most valuable set of items that fits.
#   Each unit is a separate 0/1 choice, so quantity 3 means "up to 3 units".
# * The greedy (value/weight) answer is shown alongside for comparison.
#
# Run with  --cli  to use a text version instead of the GUI.

import sys

SAMPLE_ITEMS = [
    # name, weight (kg), value (Rs.), quantity in stock
    ("Laptop", 3, 55000, 2),
    ("LED Television", 12, 42000, 1),
    ("Refrigerator", 60, 38000, 1),
    ("Washing Machine", 55, 30000, 1),
    ("Microwave Oven", 15, 12000, 2),
    ("Air Conditioner", 45, 40000, 1),
    ("Smartphone Box (10)", 4, 80000, 1),
    ("Office Chair", 14, 7000, 3),
    ("Printer", 9, 9000, 2),
    ("Water Purifier", 10, 11000, 1),
]


def expand_units(items):
    """Turn (name, weight, value, qty) into one 0/1 entry per unit."""
    units = []
    for idx, (name, w, v, q) in enumerate(items):
        units.extend((idx, name, w, v) for _ in range(q))
    return units


def knapsack_dp(items, capacity):
    """Return (best_value, {item_index: units_chosen}) using 0/1 knapsack DP.

    Uses a 1-D table dp[c] plus a keep[] table for backtracking.
    """
    units = expand_units(items)
    n = len(units)
    dp = [0] * (capacity + 1)
    keep = [bytearray(capacity + 1) for _ in range(n)]
    for k, (_, _, w, v) in enumerate(units):
        for c in range(capacity, w - 1, -1):      # go downwards so each unit is used once
            if dp[c - w] + v > dp[c]:
                dp[c] = dp[c - w] + v
                keep[k][c] = 1
    chosen = {}
    c = capacity
    for k in range(n - 1, -1, -1):
        if keep[k][c]:
            idx, _, w, _ = units[k]
            chosen[idx] = chosen.get(idx, 0) + 1
            c -= w
    return dp[capacity], chosen


def knapsack_greedy(items, capacity):
    units = sorted(expand_units(items), key=lambda u: u[3] / u[2], reverse=True)
    chosen, value, left = {}, 0, capacity
    for idx, _, w, v in units:
        if w <= left:
            chosen[idx] = chosen.get(idx, 0) + 1
            value += v
            left -= w
    return value, chosen


def summary(items, chosen):
    weight = sum(items[i][1] * q for i, q in chosen.items())
    value = sum(items[i][2] * q for i, q in chosen.items())
    return weight, value


# ---------------- CLI version ----------------
def run_cli():
    items = list(SAMPLE_ITEMS)
    print("Warehouse items (sample data):")
    print(f"{'#':>2}  {'Item':<22}{'Wt(kg)':>7}{'Value':>9}{'Qty':>5}")
    for i, (n, w, v, q) in enumerate(items, 1):
        print(f"{i:>2}  {n:<22}{w:>7}{v:>9}{q:>5}")
    while True:
        extra = input("\nAdd item as name,weight,value,qty (Enter to continue): ").strip()
        if not extra:
            break
        try:
            n, w, v, q = [p.strip() for p in extra.split(",")]
            items.append((n, int(w), int(v), int(q)))
        except ValueError:
            print("Format: name,weight,value,qty")
    cap_text = input("Truck capacity in kg (Enter for 100): ").strip()
    capacity = int(cap_text) if cap_text else 100

    for title, fn in (("Dynamic Programming (optimal)", knapsack_dp),
                      ("Greedy by value/weight", knapsack_greedy)):
        _, chosen = fn(items, capacity)
        weight, value = summary(items, chosen)
        print(f"\n{title}: value Rs.{value:,} using {weight}/{capacity} kg")
        for i, q in sorted(chosen.items()):
            print(f"   {q} x {items[i][0]}")


# ---------------- GUI version ----------------
def run_gui():
    import tkinter as tk
    from tkinter import messagebox, ttk

    root = tk.Tk()
    root.title("Warehouse Inventory Optimizer - 0/1 Knapsack")
    root.geometry("980x640")
    items = list(SAMPLE_ITEMS)

    # ---- left: inventory ----
    left = ttk.Frame(root, padding=10)
    left.pack(side="left", fill="both", expand=True)
    ttk.Label(left, text="Warehouse inventory", font=("", 14, "bold")).pack(anchor="w")

    cols = ("name", "weight", "value", "qty", "ratio")
    inv = ttk.Treeview(left, columns=cols, show="headings", height=14)
    for col, text, width in zip(cols, ("Item", "Weight (kg)", "Value (Rs.)", "Qty", "Value/kg"),
                                (200, 90, 100, 50, 90)):
        inv.heading(col, text=text)
        inv.column(col, width=width, anchor="w" if col == "name" else "e")
    inv.pack(fill="both", expand=True, pady=6)

    form = ttk.Frame(left)
    form.pack(fill="x")
    entries = {}
    for label, key, width in (("Name", "name", 18), ("Weight", "weight", 7),
                              ("Value", "value", 9), ("Qty", "qty", 4)):
        ttk.Label(form, text=label).pack(side="left")
        e = ttk.Entry(form, width=width)
        e.pack(side="left", padx=(2, 8))
        entries[key] = e
    entries["qty"].insert(0, "1")

    def refresh_inventory():
        inv.delete(*inv.get_children())
        for i, (n, w, v, q) in enumerate(items):
            inv.insert("", "end", iid=str(i), values=(n, w, f"{v:,}", q, f"{v / w:,.0f}"))

    def add_item():
        try:
            name = entries["name"].get().strip()
            w, v, q = (int(entries[k].get()) for k in ("weight", "value", "qty"))
            if not name or w <= 0 or v < 0 or q <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid item", "Enter a name, positive weight/qty and a value")
            return
        items.append((name, w, v, q))
        for e in entries.values():
            e.delete(0, "end")
        entries["qty"].insert(0, "1")
        refresh_inventory()

    def remove_selected():
        for iid in sorted(map(int, inv.selection()), reverse=True):
            del items[iid]
        refresh_inventory()

    def reset_sample():
        items[:] = SAMPLE_ITEMS
        refresh_inventory()

    btns = ttk.Frame(left)
    btns.pack(fill="x", pady=6)
    ttk.Button(btns, text="Add item", command=add_item).pack(side="left")
    ttk.Button(btns, text="Remove selected", command=remove_selected).pack(side="left", padx=4)
    ttk.Button(btns, text="Load sample data", command=reset_sample).pack(side="left")

    # ---- right: optimizer ----
    right = ttk.Frame(root, padding=10)
    right.pack(side="right", fill="both", expand=True)
    ttk.Label(right, text="Truck loading plan", font=("", 14, "bold")).pack(anchor="w")

    row = ttk.Frame(right)
    row.pack(anchor="w", pady=6)
    ttk.Label(row, text="Truck capacity (kg):").pack(side="left")
    cap_entry = ttk.Entry(row, width=8)
    cap_entry.insert(0, "100")
    cap_entry.pack(side="left", padx=4)

    bar = tk.Canvas(right, height=26, bg="#eee", highlightthickness=0)
    result = tk.Text(right, width=48, height=22, font=("Menlo", 11), relief="flat",
                     background="#f6f8fa")
    result.tag_configure("h", font=("Menlo", 12, "bold"))
    result.tag_configure("good", foreground="#2a9d8f")
    result.tag_configure("warn", foreground="#e76f51")

    def optimize():
        try:
            capacity = int(cap_entry.get())
            if capacity <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid capacity", "Capacity must be a positive whole number")
            return
        if not items:
            messagebox.showinfo("No items", "Add some items first")
            return
        _, dp_choice = knapsack_dp(items, capacity)
        _, gr_choice = knapsack_greedy(items, capacity)
        dp_w, dp_v = summary(items, dp_choice)
        gr_w, gr_v = summary(items, gr_choice)

        result.delete("1.0", "end")
        result.insert("end", "Recommended load (Dynamic Programming)\n", "h")
        for i, q in sorted(dp_choice.items(), key=lambda kv: -items[kv[0]][2]):
            n, w, v, _ = items[i]
            result.insert("end", f"  {q} x {n:<22} {w * q:>4} kg  Rs.{v * q:>9,}\n")
        result.insert("end", f"\n  Total weight: {dp_w} / {capacity} kg\n")
        result.insert("end", f"  Total value : Rs.{dp_v:,}\n\n", "good")

        result.insert("end", "Greedy by value/kg (for comparison)\n", "h")
        for i, q in sorted(gr_choice.items(), key=lambda kv: -items[kv[0]][2]):
            n, w, v, _ = items[i]
            result.insert("end", f"  {q} x {n:<22} {w * q:>4} kg  Rs.{v * q:>9,}\n")
        result.insert("end", f"\n  Total weight: {gr_w} / {capacity} kg\n")
        result.insert("end", f"  Total value : Rs.{gr_v:,}\n\n")
        if gr_v < dp_v:
            result.insert("end", f"DP earns Rs.{dp_v - gr_v:,} more than greedy.\n", "warn")
        else:
            result.insert("end", "Greedy matches the optimum for this input.\n", "good")

        # capacity usage bar
        bar.delete("all")
        width = bar.winfo_width() or 400
        frac = dp_w / capacity
        bar.create_rectangle(0, 0, width * frac, 26, fill="#2a9d8f", outline="")
        bar.create_text(width / 2, 13, text=f"Capacity used: {frac:.0%}", font=("", 11, "bold"))

        # highlight chosen rows in the inventory
        inv.selection_set([str(i) for i in dp_choice])

    ttk.Button(row, text="Optimize load", command=optimize).pack(side="left", padx=6)
    bar.pack(fill="x", pady=6)
    result.pack(fill="both", expand=True)

    refresh_inventory()
    root.after(100, optimize)
    root.mainloop()


if __name__ == "__main__":
    if "--cli" in sys.argv:
        run_cli()
    else:
        run_gui()
