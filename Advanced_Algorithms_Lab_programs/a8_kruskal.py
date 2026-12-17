def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])   # path compression
    return parent[x]

def kruskal(n, edges):
    parent, mst = list(range(n)), []
    for w, u, v in sorted(edges):
        a, b = find(parent, u), find(parent, v)
        if a != b:                            # no cycle
            parent[a] = b
            mst.append((u, v, w))
    return mst

n, e = map(int, input("Enter vertices and edges: ").split())
print("Enter edges (u v weight):")
edges = []
for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))
mst = kruskal(n, edges)
print("Edges in MST:")
for u, v, w in mst:
    print(f"{u} - {v} : {w}")
if len(mst) < n - 1:
    print("Graph is not connected")
else:
    print("Minimum cost =", sum(w for _, _, w in mst))
