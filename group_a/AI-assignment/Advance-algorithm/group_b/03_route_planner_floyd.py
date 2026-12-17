# City Route Planner using Floyd-Warshall (All-Pairs Shortest Paths) - tkinter GUI
#
# * A sample city map with landmarks and roads (distances in km).
# * Floyd's algorithm computes the shortest path between EVERY pair once.
# * Pick a start and destination (from the drop-downs or by clicking two
#   landmarks on the map) and the shortest route is highlighted step by step.
# * You can add your own road or close (remove) a road; paths are recomputed.

import math
import tkinter as tk
from tkinter import messagebox, ttk

INF = float("inf")

# name: (x, y) position on a 900 x 600 map
LANDMARKS = {
    "Railway Station": (90, 300),
    "Bus Depot": (200, 130),
    "City Hospital": (230, 470),
    "Central Market": (360, 290),
    "Town Hall": (430, 120),
    "University": (520, 470),
    "City Museum": (600, 250),
    "Botanical Garden": (720, 110),
    "Sports Stadium": (760, 400),
    "Airport": (860, 260),
    "Lake View Park": (420, 560),
    "IT Park": (650, 560),
}

# (landmark A, landmark B, distance in km) - roads are two-way
ROADS = [
    ("Railway Station", "Bus Depot", 4),
    ("Railway Station", "City Hospital", 5),
    ("Railway Station", "Central Market", 6),
    ("Bus Depot", "Town Hall", 5),
    ("Bus Depot", "Central Market", 4),
    ("City Hospital", "Central Market", 4),
    ("City Hospital", "Lake View Park", 6),
    ("Central Market", "Town Hall", 3),
    ("Central Market", "City Museum", 6),
    ("Central Market", "University", 5),
    ("Town Hall", "City Museum", 4),
    ("Town Hall", "Botanical Garden", 7),
    ("University", "Lake View Park", 3),
    ("University", "IT Park", 4),
    ("University", "City Museum", 5),
    ("City Museum", "Botanical Garden", 3),
    ("City Museum", "Sports Stadium", 4),
    ("Botanical Garden", "Airport", 6),
    ("Sports Stadium", "Airport", 3),
    ("Sports Stadium", "IT Park", 4),
    ("Lake View Park", "IT Park", 5),
]


def floyd_warshall(n, edges):
    """edges: dict {(i, j): w} (undirected). Returns dist and next-hop matrices."""
    dist = [[INF] * n for _ in range(n)]
    nxt = [[None] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
        nxt[i][i] = i
    for (i, j), w in edges.items():
        if w < dist[i][j]:
            dist[i][j] = dist[j][i] = w
            nxt[i][j], nxt[j][i] = j, i
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            for j in range(n):
                if dik + dist[k][j] < dist[i][j]:
                    dist[i][j] = dik + dist[k][j]
                    nxt[i][j] = nxt[i][k]
    return dist, nxt


def build_path(nxt, i, j):
    if nxt[i][j] is None:
        return []
    path = [i]
    while i != j:
        i = nxt[i][j]
        path.append(i)
    return path


class RoutePlanner:
    R = 11

    def __init__(self, root):
        self.root = root
        root.title("City Route Planner - Floyd's Algorithm")
        root.geometry("1250x660")

        self.names = list(LANDMARKS)
        self.index = {name: i for i, name in enumerate(self.names)}
        self.edges = {}
        for a, b, w in ROADS:
            self.add_edge(a, b, w)

        self.route = []
        self.anim_job = None
        self.click_pick = []

        self.build_ui()
        self.recompute()

    def add_edge(self, a, b, w):
        i, j = sorted((self.index[a], self.index[b]))
        self.edges[(i, j)] = w

    # ---------------- UI ----------------
    def build_ui(self):
        panel = ttk.Frame(self.root, padding=12)
        panel.pack(side="left", fill="y")

        ttk.Label(panel, text="Plan a route", font=("", 14, "bold")).pack(anchor="w")
        ttk.Label(panel, text="Start point").pack(anchor="w", pady=(10, 0))
        self.src = ttk.Combobox(panel, values=self.names, state="readonly", width=26)
        self.src.pack(anchor="w")
        self.src.set("Railway Station")
        ttk.Label(panel, text="Destination").pack(anchor="w", pady=(8, 0))
        self.dst = ttk.Combobox(panel, values=self.names, state="readonly", width=26)
        self.dst.pack(anchor="w")
        self.dst.set("Airport")
        for cb in (self.src, self.dst):
            cb.bind("<<ComboboxSelected>>", lambda e: self.find_route())

        row = ttk.Frame(panel)
        row.pack(anchor="w", pady=8)
        ttk.Button(row, text="Find shortest route", command=self.find_route).pack(side="left")
        ttk.Button(row, text="⇄ Swap", command=self.swap).pack(side="left", padx=4)

        ttk.Label(panel, text="Tip: click two landmarks on the map\nto choose start and destination.",
                  foreground="#666").pack(anchor="w")

        self.result = tk.Text(panel, width=34, height=12, font=("Menlo", 11),
                              wrap="word", relief="flat", background="#f6f8fa")
        self.result.pack(anchor="w", pady=10)

        ttk.Separator(panel).pack(fill="x", pady=6)
        ttk.Label(panel, text="Edit roads", font=("", 12, "bold")).pack(anchor="w")
        self.road_a = ttk.Combobox(panel, values=self.names, state="readonly", width=26)
        self.road_a.pack(anchor="w", pady=2)
        self.road_b = ttk.Combobox(panel, values=self.names, state="readonly", width=26)
        self.road_b.pack(anchor="w", pady=2)
        row = ttk.Frame(panel)
        row.pack(anchor="w", pady=2)
        ttk.Label(row, text="Distance (km):").pack(side="left")
        self.road_w = ttk.Entry(row, width=6)
        self.road_w.pack(side="left", padx=4)
        row = ttk.Frame(panel)
        row.pack(anchor="w", pady=4)
        ttk.Button(row, text="Add / update road", command=self.add_road).pack(side="left")
        ttk.Button(row, text="Close road", command=self.remove_road).pack(side="left", padx=4)
        ttk.Button(panel, text="Show distance table", command=self.show_table).pack(anchor="w", pady=4)

        self.canvas = tk.Canvas(self.root, bg="#fbfaf5", highlightthickness=0)
        self.canvas.pack(side="right", fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.on_click)

    def draw_map(self, upto=None):
        """Draw the map; highlight the first `upto` segments of the current route."""
        c = self.canvas
        c.delete("all")
        route_edges = set()
        shown = self.route if upto is None else self.route[:upto + 1]
        for a, b in zip(shown, shown[1:]):
            route_edges.add(tuple(sorted((a, b))))

        for (i, j), w in self.edges.items():
            x1, y1 = LANDMARKS[self.names[i]]
            x2, y2 = LANDMARKS[self.names[j]]
            on_route = (i, j) in route_edges
            c.create_line(x1, y1, x2, y2, fill="#e63946" if on_route else "#c9c9c9",
                          width=6 if on_route else 3, capstyle="round")
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            c.create_rectangle(mx - 13, my - 9, mx + 13, my + 9, fill="white", outline="")
            c.create_text(mx, my, text=f"{w}", font=("", 9, "bold"),
                          fill="#e63946" if on_route else "#777")

        src, dst = self.src.get(), self.dst.get()
        for name, (x, y) in LANDMARKS.items():
            i = self.index[name]
            if name == src:
                fill = "#2a9d8f"
            elif name == dst:
                fill = "#e76f51"
            elif i in shown:
                fill = "#f4a261"
            else:
                fill = "#457b9d"
            r = self.R + (4 if name in (src, dst) else 0)
            c.create_oval(x - r, y - r, x + r, y + r, fill=fill, outline="white", width=2)
            c.create_text(x, y - r - 10, text=name, font=("", 10, "bold"), fill="#1d3557")

    # ---------------- logic ----------------
    def recompute(self):
        self.dist, self.nxt = floyd_warshall(len(self.names), self.edges)
        self.find_route()

    def find_route(self):
        if self.anim_job:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None
        s, d = self.index[self.src.get()], self.index[self.dst.get()]
        self.route = build_path(self.nxt, s, d)
        self.result.delete("1.0", "end")
        if not self.route:
            self.result.insert("end", "No route exists between these points.")
            self.draw_map()
            return
        if s == d:
            self.result.insert("end", "Start and destination are the same.")
            self.draw_map()
            return
        lines = [f"Shortest distance: {self.dist[s][d]} km",
                 f"Stops: {len(self.route) - 2}", "", "Route:"]
        for k, (a, b) in enumerate(zip(self.route, self.route[1:]), 1):
            w = self.edges[tuple(sorted((a, b)))]
            lines.append(f"{k}. {self.names[a]}\n   → {self.names[b]}  ({w} km)")
        self.result.insert("end", "\n".join(lines))
        self.animate(0)

    def animate(self, step):
        """Reveal the route one road at a time."""
        self.draw_map(upto=step)
        if step < len(self.route) - 1:
            self.anim_job = self.root.after(350, self.animate, step + 1)
        else:
            self.anim_job = None

    def swap(self):
        s, d = self.src.get(), self.dst.get()
        self.src.set(d)
        self.dst.set(s)
        self.find_route()

    def on_click(self, event):
        for name, (x, y) in LANDMARKS.items():
            if (event.x - x) ** 2 + (event.y - y) ** 2 <= (self.R + 6) ** 2:
                self.click_pick.append(name)
                if len(self.click_pick) == 1:
                    self.src.set(name)
                    self.draw_map()
                else:
                    self.dst.set(name)
                    self.click_pick = []
                    self.find_route()
                return

    def add_road(self):
        a, b = self.road_a.get(), self.road_b.get()
        try:
            w = float(self.road_w.get())
            if not math.isfinite(w):              # reject "nan" / "inf"
                raise ValueError
            w = int(w) if w.is_integer() else w
        except ValueError:
            messagebox.showerror("Invalid", "Enter a numeric distance")
            return
        if not a or not b or a == b or w <= 0:
            messagebox.showerror("Invalid", "Pick two different landmarks and a positive distance")
            return
        self.add_edge(a, b, w)
        self.recompute()

    def remove_road(self):
        a, b = self.road_a.get(), self.road_b.get()
        if not a or not b:
            return
        key = tuple(sorted((self.index[a], self.index[b])))
        if key not in self.edges:
            messagebox.showinfo("No road", f"There is no direct road between {a} and {b}")
            return
        del self.edges[key]
        self.recompute()

    def show_table(self):
        win = tk.Toplevel(self.root)
        win.title("All-pairs shortest distances (km)")
        cols = [f"c{i}" for i in range(len(self.names))]
        tree = ttk.Treeview(win, columns=["from"] + cols, show="headings", height=len(self.names))
        tree.heading("from", text="From \\ To")
        tree.column("from", width=130)
        for col, name in zip(cols, self.names):
            tree.heading(col, text=name.split()[-1][:9])   # e.g. "Station", "Hospital"
            tree.column(col, width=75, anchor="center")
        for i, name in enumerate(self.names):
            tree.insert("", "end", values=[name] + ["∞" if d == INF else d for d in self.dist[i]])
        tree.pack(fill="both", expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    RoutePlanner(root)
    root.mainloop()
