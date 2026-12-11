# Breadth First Search (BFS) and Depth First Search (DFS) for a given graph.
# DFS is shown both recursively and non-recursively (explicit stack).

from collections import deque


def build_graph(vertices, edges, directed=False):
    graph = {v: [] for v in vertices}
    for u, v in edges:
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, [])
        if not directed:
            graph[v].append(u)
    for v in graph:                       # visit neighbours in a predictable order
        graph[v].sort()
    return graph


def bfs(graph, start):
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def dfs_recursive(graph, vertex, visited=None, order=None):
    if visited is None:
        visited, order = set(), []
    visited.add(vertex)
    order.append(vertex)
    for neighbour in graph[vertex]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited, order)
    return order


def dfs_iterative(graph, start):
    visited = set()
    order = []
    stack = [start]
    while stack:
        vertex = stack.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        order.append(vertex)
        for neighbour in reversed(graph[vertex]):  # reversed keeps same order as recursive DFS
            if neighbour not in visited:
                stack.append(neighbour)
    return order


def print_graph(graph):
    print("\nAdjacency list:")
    for v, neighbours in graph.items():
        print(f"  {v}: {' '.join(neighbours) if neighbours else '-'}")


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT_VERTICES = "A B C D E F G"
    DEFAULT_EDGES = "A-B A-C B-D B-E C-F E-G F-G"

    v_text = input(f"Enter vertices separated by space (Enter for '{DEFAULT_VERTICES}'): ").strip()
    vertices = (v_text or DEFAULT_VERTICES).split()

    e_text = input(f"Enter edges as u-v separated by space (Enter for '{DEFAULT_EDGES}'): ").strip()
    edges = [tuple(e.split("-")) for e in (e_text or DEFAULT_EDGES).split()]

    directed = input("Is the graph directed? (y/N): ").strip().lower() == "y"
    graph = build_graph(vertices, edges, directed)
    print_graph(graph)

    start = input(f"Enter start vertex (Enter for {vertices[0]}): ").strip() or vertices[0]
    if start not in graph:
        print(f"Vertex {start} is not in the graph")
    else:
        print("\nBFS traversal            :", " -> ".join(bfs(graph, start)))
        print("DFS traversal (recursive):", " -> ".join(dfs_recursive(graph, start)))
        print("DFS traversal (iterative):", " -> ".join(dfs_iterative(graph, start)))
