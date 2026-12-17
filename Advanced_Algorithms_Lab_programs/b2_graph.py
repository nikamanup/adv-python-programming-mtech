import math
import tkinter as tk
from collections import deque

def parse(text):
    """'A:B,C; B:D' -> undirected adjacency list"""
    g = {}
    for part in filter(str.strip, text.split(";")):
        node, _, nbrs = part.partition(":")
        node = node.strip()
        g.setdefault(node, set())
        for n in filter(None, (x.strip() for x in nbrs.split(","))):
            g[node].add(n)
            g.setdefault(n, set()).add(node)
    return {k: sorted(v) for k, v in sorted(g.items())}

def bfs(g, s):
    seen, q, order = {s}, deque([s]), []
    while q:
        u = q.popleft()
        order.append(u)
        for v in g[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return order

def dfs(g, s, seen=None):
    seen = set() if seen is None else seen
    seen.add(s)
    order = [s]
    for v in g[s]:
        if v not in seen:
            order += dfs(g, v, seen)
    return order

class App:
    def __init__(self, root):
        self.root, self.job = root, None
        root.title("BFS / DFS Visualizer")
        top = tk.Frame(root)
        top.pack(pady=6)
        tk.Label(top, text="Adjacency list:").grid(row=0, column=0)
        self.graph = tk.Entry(top, width=46)
        self.graph.insert(0, "A:B,C; B:D,E; C:F; E:F")
        self.graph.grid(row=0, column=1, columnspan=3)
        tk.Label(top, text="Start:").grid(row=1, column=0)
        self.start = tk.Entry(top, width=5)
        self.start.insert(0, "A")
        self.start.grid(row=1, column=1)
        tk.Button(top, text="Run BFS", command=lambda: self.run(bfs)).grid(row=1, column=2)
        tk.Button(top, text="Run DFS", command=lambda: self.run(dfs)).grid(row=1, column=3)
        self.canvas = tk.Canvas(root, width=560, height=380, bg="white")
        self.canvas.pack()
        self.status = tk.Label(root, text="", font=("Arial", 12, "bold"))
        self.status.pack(pady=6)

    def draw(self, g, visited):
        c = self.canvas
        c.delete("all")
        pos = {}
        for i, n in enumerate(g):
            a = 2 * math.pi * i / len(g) - math.pi / 2
            pos[n] = (280 + 150 * math.cos(a), 190 + 150 * math.sin(a))
        for u in g:
            for v in g[u]:
                c.create_line(*pos[u], *pos[v], width=2, fill="gray")
        for n, (x, y) in pos.items():
            colour = "orange" if n in visited else "lightblue"
            c.create_oval(x - 22, y - 22, x + 22, y + 22, fill=colour)
            label = f"{n} ({visited.index(n) + 1})" if n in visited else n
            c.create_text(x, y, text=label, font=("Arial", 11, "bold"))

    def run(self, algo):
        if self.job:
            self.root.after_cancel(self.job)
        g, s = parse(self.graph.get()), self.start.get().strip()
        if s not in g:
            self.status.config(text="Start vertex not in graph")
            return
        self.step(g, algo(g, s), 1, algo.__name__.upper())

    def step(self, g, order, k, name):
        self.draw(g, order[:k])
        self.status.config(text=f"{name}: " + " -> ".join(order[:k]))
        if k < len(order):
            self.job = self.root.after(700, self.step, g, order, k + 1, name)

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
