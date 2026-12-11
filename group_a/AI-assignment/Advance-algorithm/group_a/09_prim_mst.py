# Minimum Cost Spanning Tree using Prim's Algorithm
# Start from one vertex and repeatedly add the cheapest edge that connects
# a vertex inside the tree to a vertex outside it.
# The graph is entered as a cost adjacency matrix (0 = no edge).

INF = float("inf")


def prim(cost, start=0):
    n = len(cost)
    in_tree = [False] * n
    key = [INF] * n          # cheapest known edge weight to reach each vertex
    parent = [-1] * n
    key[start] = 0

    for _ in range(n):
        # pick the vertex outside the tree with the smallest key
        u = -1
        for v in range(n):
            if not in_tree[v] and (u == -1 or key[v] < key[u]):
                u = v
        if key[u] == INF:
            raise ValueError("Graph is not connected, no spanning tree exists")
        in_tree[u] = True
        if parent[u] != -1:
            print(f"  add edge {parent[u]} -- {u}  (weight {cost[parent[u]][u]})")

        # update keys of neighbours that are still outside the tree
        for v in range(n):
            if cost[u][v] and not in_tree[v] and cost[u][v] < key[v]:
                key[v] = cost[u][v]
                parent[v] = u

    mst = [(parent[v], v, cost[parent[v]][v]) for v in range(n) if parent[v] != -1]
    return mst, sum(w for _, _, w in mst)


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0],
    ]

    n_text = input("Enter number of vertices (Enter to use the sample 5x5 graph): ").strip()
    if n_text:
        n = int(n_text)
        print(f"Enter the {n}x{n} cost matrix row by row (0 = no edge):")
        cost = [list(map(int, input(f"Row {i}: ").split())) for i in range(n)]
    else:
        cost = DEFAULT
        print("Cost matrix:")
        for row in cost:
            print("  ", row)

    s_text = input("Enter start vertex (Enter for 0): ").strip()
    print("\nPrim's algorithm steps:")
    mst, total = prim(cost, int(s_text) if s_text else 0)

    print("\nEdges in the Minimum Spanning Tree:")
    for u, v, w in mst:
        print(f"  {u} -- {v}   weight {w}")
    print("Minimum cost:", total)
