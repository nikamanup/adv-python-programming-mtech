from collections import deque

def bfs(graph, start):
    seen, queue, order = {start}, deque([start]), []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return order

def dfs(graph, u, seen, order):
    seen.add(u)
    order.append(u)
    for v in graph[u]:
        if v not in seen:
            dfs(graph, v, seen, order)
    return order

n, e = map(int, input("Enter vertices and edges: ").split())
graph = [[] for _ in range(n)]
print(f"Enter {e} undirected edges (u v):")
for _ in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
for neighbours in graph:
    neighbours.sort()
start = int(input("Start vertex: "))
print("BFS:", bfs(graph, start))
print("DFS:", dfs(graph, start, set(), []))
