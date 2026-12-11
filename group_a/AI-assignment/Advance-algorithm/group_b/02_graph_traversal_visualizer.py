# Graph Traversal Visualizer (BFS and DFS) - tkinter GUI
#
# * Enter a graph as an adjacency LIST or an adjacency MATRIX.
# * Choose BFS or DFS and a start vertex.
# * Watch the traversal animate: the current vertex, the frontier
#   (queue for BFS / stack for DFS), visited vertices and tree edges.

import math
import tkinter as tk
from collections import deque
from tkinter import messagebox, ttk

SAMPLE_LIST = """A: B C
B: A D E
C: A F
D: B
E: B G
F: C G
G: E F"""

SAMPLE_MATRIX = """  A B C D E F
A 0 1 1 0 0 0
B 1 0 0 1 1 0
C 1 0 0 0 0 1
D 0 1 0 0 0 0
E 0 1 0 0 0 1
F 0 0 1 0 1 0"""

COLORS = {
    "unvisited": "#e8eef7",
    "frontier": "#ffd166",
    "current": "#ef476f",
    "visited": "#06d6a0",
    "edge": "#b0b8c4",
    "tree_edge": "#118ab2",
}


# ---------------- Parsing ----------------
def parse_adjacency_list(text, directed=False):
    graph = {}
    for line in text.strip().splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"Line '{line}' must look like  A: B C")
        vertex, rest = line.split(":", 1)
        vertex = vertex.strip()
        graph.setdefault(vertex, [])
        for nb in rest.replace(",", " ").split():
            graph.setdefault(nb, [])
            if nb not in graph[vertex]:
                graph[vertex].append(nb)
            if not directed and vertex not in graph[nb]:
                graph[nb].append(vertex)
    return graph


def parse_adjacency_matrix(text):
    rows = [r.split() for r in text.strip().splitlines() if r.strip()]
    if not rows:
        raise ValueError("Matrix is empty")
    # optional header row of labels
    if all(not tok.lstrip("-").isdigit() for tok in rows[0]):
        labels = rows[0]
        rows = rows[1:]
        rows = [r[1:] if len(r) == len(labels) + 1 else r for r in rows]
    else:
        labels = [str(i) for i in range(len(rows))]
    n = len(labels)
    if len(rows) != n or any(len(r) != n for r in rows):
        raise ValueError(f"Matrix must be {n} x {n}")
    graph = {v: [] for v in labels}
    for i in range(n):
        for j in range(n):
            if rows[i][j] not in ("0", "-"):
                graph[labels[i]].append(labels[j])
    return graph


# ---------------- Traversals that record every step ----------------
def bfs_steps(graph, start):
    """Yield (current, frontier, visited, tree_edge, message) at each step."""
    visited = {start}
    queue = deque([start])
    order = []
    yield None, list(queue), set(), None, f"Enqueue start vertex {start}"
    while queue:
        u = queue.popleft()
        order.append(u)
        yield u, list(queue), set(order), None, f"Dequeue {u} and visit it"
        for v in sorted(graph[u]):
            if v not in visited:
                visited.add(v)
                queue.append(v)
                yield u, list(queue), set(order), (u, v), f"Discover {v} from {u}, enqueue it"
    yield None, [], set(order), None, "BFS complete: " + " -> ".join(order)


def dfs_steps(graph, start):
    visited = set()
    order = []
    stack = [(start, None)]
    yield None, [start], set(), None, f"Push start vertex {start}"
    while stack:
        u, parent = stack.pop()
        if u in visited:
            yield None, [s for s, _ in stack], set(order), None, f"Pop {u}: already visited, skip"
            continue
        visited.add(u)
        order.append(u)
        edge = (parent, u) if parent is not None else None
        yield u, [s for s, _ in stack], set(order), edge, f"Pop {u} and visit it"
        pushed = [v for v in sorted(graph[u], reverse=True) if v not in visited]
        for v in pushed:
            stack.append((v, u))
        if pushed:
            yield u, [s for s, _ in stack], set(order), None, \
                f"Push unvisited neighbours of {u}: {', '.join(reversed(pushed))}"
    yield None, [], set(order), None, "DFS complete: " + " -> ".join(order)


# ---------------- GUI ----------------
class GraphVisualizer:
    RADIUS = 22

    def __init__(self, root):
        self.root = root
        root.title("Graph Traversal Visualizer - BFS & DFS")
        root.geometry("1050x650")

        self.graph = {}
        self.positions = {}
        self.steps = None
        self.running = False
        self.order = []
        self.tree_edges = []

        self.build_controls()
        self.canvas = tk.Canvas(root, bg="white", highlightthickness=0)
        self.canvas.pack(side="right", fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e: self.layout_and_draw())
        self.load_graph()

    def build_controls(self):
        panel = ttk.Frame(self.root, padding=10)
        panel.pack(side="left", fill="y")

        ttk.Label(panel, text="Input format", font=("", 11, "bold")).pack(anchor="w")
        self.fmt = tk.StringVar(value="list")
        ttk.Radiobutton(panel, text="Adjacency list  (A: B C)", value="list",
                        variable=self.fmt, command=self.fill_sample).pack(anchor="w")
        ttk.Radiobutton(panel, text="Adjacency matrix", value="matrix",
                        variable=self.fmt, command=self.fill_sample).pack(anchor="w")
        self.directed = tk.BooleanVar(value=False)
        ttk.Checkbutton(panel, text="Directed (list input only)",
                        variable=self.directed).pack(anchor="w", pady=(2, 6))

        self.text = tk.Text(panel, width=32, height=12, font=("Menlo", 11))
        self.text.pack()
        self.text.insert("1.0", SAMPLE_LIST)

        row = ttk.Frame(panel)
        row.pack(fill="x", pady=6)
        ttk.Button(row, text="Load graph", command=self.load_graph).pack(side="left")
        ttk.Button(row, text="Sample", command=self.fill_sample).pack(side="left", padx=4)

        ttk.Label(panel, text="Algorithm", font=("", 11, "bold")).pack(anchor="w", pady=(8, 0))
        self.algo = tk.StringVar(value="BFS")
        ttk.Radiobutton(panel, text="Breadth First Search (queue)", value="BFS",
                        variable=self.algo).pack(anchor="w")
        ttk.Radiobutton(panel, text="Depth First Search (stack)", value="DFS",
                        variable=self.algo).pack(anchor="w")

        row = ttk.Frame(panel)
        row.pack(fill="x", pady=6)
        ttk.Label(row, text="Start vertex:").pack(side="left")
        self.start = ttk.Combobox(row, width=6, state="readonly")
        self.start.pack(side="left", padx=4)

        ttk.Label(panel, text="Speed (ms per step)").pack(anchor="w")
        self.speed = tk.IntVar(value=700)
        ttk.Scale(panel, from_=100, to=2000, variable=self.speed,
                  orient="horizontal").pack(fill="x")

        row = ttk.Frame(panel)
        row.pack(fill="x", pady=8)
        ttk.Button(row, text="▶ Run", command=self.run).pack(side="left")
        ttk.Button(row, text="Step", command=self.step).pack(side="left", padx=4)
        ttk.Button(row, text="Reset", command=self.reset).pack(side="left")

        self.status = ttk.Label(panel, text="", wraplength=260, foreground="#333")
        self.status.pack(anchor="w", pady=(6, 0))
        self.frontier_label = ttk.Label(panel, text="", wraplength=260)
        self.frontier_label.pack(anchor="w", pady=(4, 0))
        self.order_label = ttk.Label(panel, text="", wraplength=260, font=("", 11, "bold"))
        self.order_label.pack(anchor="w", pady=(4, 0))

        legend = ttk.Frame(panel)
        legend.pack(anchor="w", pady=10)
        for name in ("unvisited", "frontier", "current", "visited"):
            c = tk.Canvas(legend, width=14, height=14, highlightthickness=0)
            c.create_oval(1, 1, 13, 13, fill=COLORS[name], outline="#555")
            c.pack(side="left")
            ttk.Label(legend, text=name, padding=(2, 0, 8, 0)).pack(side="left")

    def fill_sample(self):
        self.text.delete("1.0", "end")
        self.text.insert("1.0", SAMPLE_LIST if self.fmt.get() == "list" else SAMPLE_MATRIX)
        self.load_graph()

    def load_graph(self):
        try:
            raw = self.text.get("1.0", "end")
            if self.fmt.get() == "list":
                graph = parse_adjacency_list(raw, self.directed.get())
            else:
                graph = parse_adjacency_matrix(raw)
        except ValueError as e:
            messagebox.showerror("Invalid graph", str(e))
            return
        if not graph:
            messagebox.showerror("Invalid graph", "Graph has no vertices")
            return
        self.graph = graph
        self.start["values"] = list(graph)
        self.start.set(next(iter(graph)))
        self.reset()

    def layout_and_draw(self):
        w = max(self.canvas.winfo_width(), 200)
        h = max(self.canvas.winfo_height(), 200)
        cx, cy = w / 2, h / 2
        r = min(w, h) / 2 - 60
        vertices = list(self.graph)
        n = len(vertices)
        self.positions = {
            v: (cx + r * math.cos(2 * math.pi * i / n - math.pi / 2),
                cy + r * math.sin(2 * math.pi * i / n - math.pi / 2))
            for i, v in enumerate(vertices)
        }
        self.draw(None, [], set())

    def is_directed(self):
        return any(u not in self.graph[v] for u in self.graph for v in self.graph[u])

    def draw(self, current, frontier, visited):
        c = self.canvas
        c.delete("all")
        directed = self.is_directed()
        tree = set(self.tree_edges)
        drawn = set()
        for u in self.graph:
            for v in self.graph[u]:
                if not directed and (v, u) in drawn:
                    continue
                drawn.add((u, v))
                is_tree = (u, v) in tree or (not directed and (v, u) in tree)
                x1, y1 = self.positions[u]
                x2, y2 = self.positions[v]
                # shorten line so arrows stop at the circle edge
                d = math.hypot(x2 - x1, y2 - y1) or 1
                k = self.RADIUS / d
                c.create_line(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k,
                              x2 - (x2 - x1) * k, y2 - (y2 - y1) * k,
                              fill=COLORS["tree_edge" if is_tree else "edge"],
                              width=4 if is_tree else 2,
                              arrow="last" if directed else "none")
        for v, (x, y) in self.positions.items():
            if v == current:
                color = COLORS["current"]
            elif v in visited:
                color = COLORS["visited"]
            elif v in frontier:
                color = COLORS["frontier"]
            else:
                color = COLORS["unvisited"]
            r = self.RADIUS
            c.create_oval(x - r, y - r, x + r, y + r, fill=color, outline="#333", width=2)
            c.create_text(x, y, text=v, font=("", 13, "bold"))
            if v in self.order:
                c.create_text(x, y - r - 12, text=f"#{self.order.index(v) + 1}",
                              fill="#118ab2", font=("", 10, "bold"))

    def reset(self):
        self.running = False
        self.steps = None
        self.order = []
        self.tree_edges = []
        self.status.config(text="Press Run to animate or Step to go one step at a time.")
        self.frontier_label.config(text="")
        self.order_label.config(text="")
        self.layout_and_draw()

    def ensure_steps(self):
        if self.steps is None:
            self.order = []
            self.tree_edges = []
            start = self.start.get()
            fn = bfs_steps if self.algo.get() == "BFS" else dfs_steps
            self.steps = fn(self.graph, start)

    def step(self):
        self.ensure_steps()
        try:
            current, frontier, visited, edge, msg = next(self.steps)
        except StopIteration:
            self.running = False
            return False
        if current is not None and current not in self.order:
            self.order.append(current)
        if edge:
            self.tree_edges.append(edge)
        name = "Queue" if self.algo.get() == "BFS" else "Stack (top at right)"
        self.status.config(text=msg)
        self.frontier_label.config(text=f"{name}: [{', '.join(frontier)}]")
        self.order_label.config(text="Order: " + " → ".join(self.order))
        self.draw(current, frontier, visited)
        return True

    def run(self):
        if self.steps is None or not self.running:
            if self.steps is None:
                self.ensure_steps()
            self.running = True
            self.tick()

    def tick(self):
        if self.running and self.step():
            self.root.after(int(self.speed.get()), self.tick)


if __name__ == "__main__":
    root = tk.Tk()
    GraphVisualizer(root)
    root.mainloop()
