# All-Pairs Shortest Paths using Floyd's (Floyd-Warshall) Algorithm
# dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]) for every k.
# Enter the weight matrix with INF (or a blank) for "no direct edge".

INF = float("inf")


def floyd_warshall(weights):
    n = len(weights)
    dist = [row[:] for row in weights]
    nxt = [[j if weights[i][j] != INF else None for j in range(n)] for i in range(n)]
    for i in range(n):
        dist[i][i] = 0
        nxt[i][i] = i

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    nxt[i][j] = nxt[i][k]
    for i in range(n):
        if dist[i][i] < 0:
            raise ValueError("Graph contains a negative cycle")
    return dist, nxt


def get_path(nxt, i, j):
    if nxt[i][j] is None:
        return []
    path = [i]
    while i != j:
        i = nxt[i][j]
        path.append(i)
    return path


def print_matrix(title, m):
    n = len(m)
    print(f"\n{title}")
    print("      " + "".join(f"{j:>6}" for j in range(n)))
    for i in range(n):
        print(f"{i:>5} " + "".join(f"{'INF' if x == INF else x:>6}" for x in m[i]))


def parse_value(token):
    return INF if token.upper() in ("INF", "I", "-") else int(token)


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT = [
        [0, 3, INF, 7],
        [8, 0, 2, INF],
        [5, INF, 0, 1],
        [2, INF, INF, 0],
    ]

    n_text = input("Enter number of vertices (Enter to use the sample 4x4 graph): ").strip()
    if n_text:
        n = int(n_text)
        print(f"Enter the {n}x{n} weight matrix row by row (use INF for no edge):")
        weights = [[parse_value(t) for t in input(f"Row {i}: ").split()] for i in range(n)]
    else:
        weights = DEFAULT

    print_matrix("Input weight matrix:", weights)
    dist, nxt = floyd_warshall(weights)
    print_matrix("All-pairs shortest distance matrix:", dist)

    print("\nShortest paths:")
    n = len(dist)
    for i in range(n):
        for j in range(n):
            if i != j:
                path = get_path(nxt, i, j)
                route = " -> ".join(map(str, path)) if path else "no path"
                d = "INF" if dist[i][j] == INF else dist[i][j]
                print(f"  {i} to {j}: distance {d:>4}   path {route}")
