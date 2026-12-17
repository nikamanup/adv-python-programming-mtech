import tkinter as tk
from tkinter import ttk

# Landmarks with canvas positions; road distances (km) are sample values
PLACES = {"Shivajinagar": (250, 150), "Pune Station": (390, 180), "Swargate": (300, 300),
          "Kothrud": (110, 270), "Hinjawadi": (60, 70), "Viman Nagar": (500, 70),
          "Hadapsar": (500, 310)}
ROADS = [("Hinjawadi", "Shivajinagar", 15), ("Hinjawadi", "Kothrud", 14),
         ("Kothrud", "Shivajinagar", 6), ("Kothrud", "Swargate", 7),
         ("Shivajinagar", "Pune Station", 3), ("Shivajinagar", "Swargate", 4),
         ("Pune Station", "Viman Nagar", 7), ("Pune Station", "Swargate", 5),
         ("Pune Station", "Hadapsar", 8), ("Swargate", "Hadapsar", 9),
         ("Viman Nagar", "Hadapsar", 9)]
NAMES = list(PLACES)
INF = float("inf")

def floyd():
    n = len(NAMES)
    dist = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    nxt = [[None] * n for _ in range(n)]
    for a, b, d in ROADS:
        i, j = NAMES.index(a), NAMES.index(b)
        dist[i][j] = dist[j][i] = d
        nxt[i][j], nxt[j][i] = j, i
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    nxt[i][j] = nxt[i][k]
    return dist, nxt

def route(src, dst):
    dist, nxt = floyd()
    i, j = NAMES.index(src), NAMES.index(dst)
    path = [src]
    while i != j:
        i = nxt[i][j]
        path.append(NAMES[i])
    return path, dist[NAMES.index(src)][j]

class App:
    def __init__(self, root):
        root.title("City Route Planner (Floyd's Algorithm)")
        top = tk.Frame(root)
        top.pack(pady=6)
        self.src = ttk.Combobox(top, values=NAMES, state="readonly", width=15)
        self.dst = ttk.Combobox(top, values=NAMES, state="readonly", width=15)
        self.src.set("Hinjawadi")
        self.dst.set("Hadapsar")
        tk.Label(top, text="From:").pack(side="left")
        self.src.pack(side="left")
        tk.Label(top, text="To:").pack(side="left")
        self.dst.pack(side="left")
        tk.Button(top, text="Find route", command=self.show).pack(side="left", padx=6)
        self.canvas = tk.Canvas(root, width=580, height=370, bg="white")
        self.canvas.pack()
        self.status = tk.Label(root, font=("Arial", 11, "bold"))
        self.status.pack(pady=6)
        self.draw([])

    def draw(self, path):
        c = self.canvas
        c.delete("all")
        used = {frozenset(p) for p in zip(path, path[1:])}
        for a, b, d in ROADS:
            (x1, y1), (x2, y2) = PLACES[a], PLACES[b]
            on = frozenset((a, b)) in used
            c.create_line(x1, y1, x2, y2, fill="red" if on else "gray", width=5 if on else 1)
            c.create_text((x1 + x2) / 2, (y1 + y2) / 2 - 8, text=f"{d} km")
        for name, (x, y) in PLACES.items():
            c.create_oval(x - 9, y - 9, x + 9, y + 9, fill="orange" if name in path else "lightblue")
            c.create_text(x, y + 21, text=name, font=("Arial", 10, "bold"))

    def show(self):
        path, km = route(self.src.get(), self.dst.get())
        self.draw(path)
        self.status.config(text=f"{' -> '.join(path)}  |  {km} km")

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
