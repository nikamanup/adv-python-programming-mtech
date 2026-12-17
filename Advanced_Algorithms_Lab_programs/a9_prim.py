INF = float("inf")

def prim(graph):
    n = len(graph)
    key, parent, in_tree = [INF] * n, [None] * n, [False] * n
    key[0], mst = 0, []
    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=lambda i: key[i])
        if key[u] == INF:
            break                             # disconnected
        in_tree[u] = True
        if parent[u] is not None:
            mst.append((parent[u], u, key[u]))
        for v in range(n):
            if not in_tree[v] and graph[u][v] < key[v]:
                key[v], parent[v] = graph[u][v], u
    return mst

n, e = map(int, input("Enter vertices and edges: ").split())
graph = [[INF] * n for _ in range(n)]
print("Enter edges (u v weight):")
for _ in range(e):
    u, v, w = map(int, input().split())
    graph[u][v] = graph[v][u] = min(graph[u][v], w)
mst = prim(graph)
print("Edges in MST:")
for u, v, w in mst:
    print(f"{u} - {v} : {w}")
if len(mst) < n - 1:
    print("Graph is not connected")
else:
    print("Minimum cost =", sum(w for _, _, w in mst))
