# Minimum Cost Spanning Tree using Kruskal's Algorithm
# Sort all edges by weight and add each edge unless it forms a cycle.
# Cycles are detected with a Disjoint Set (Union-Find) structure.


class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])   # path compression
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                                 # same set -> cycle
        if self.rank[ra] < self.rank[rb]:                # union by rank
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal(n, edges):
    """edges: list of (u, v, weight) with vertices numbered 0..n-1."""
    ds = DisjointSet(n)
    mst = []
    total = 0
    print("\nStep  Edge      Weight  Action")
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if ds.union(u, v):
            mst.append((u, v, w))
            total += w
            action = "added"
        else:
            action = "rejected (forms cycle)"
        print(f"{len(mst):>4}  ({u}, {v})  {w:>6}  {action}")
        if len(mst) == n - 1:
            break
    if len(mst) != n - 1:
        raise ValueError("Graph is not connected, no spanning tree exists")
    return mst, total


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT_N = 6
    DEFAULT_EDGES = "0-1-4 0-2-4 1-2-2 2-3-3 2-5-2 2-4-4 3-4-3 5-4-3"

    n_text = input(f"Enter number of vertices (Enter for {DEFAULT_N}): ").strip()
    n = int(n_text) if n_text else DEFAULT_N

    e_text = input(f"Enter edges as u-v-weight separated by space\n"
                   f"(Enter for '{DEFAULT_EDGES}'): ").strip()
    edges = [tuple(map(int, e.split("-"))) for e in (e_text or DEFAULT_EDGES).split()]

    mst, total = kruskal(n, edges)
    print("\nEdges in the Minimum Spanning Tree:")
    for u, v, w in mst:
        print(f"  {u} -- {v}   weight {w}")
    print("Minimum cost:", total)
