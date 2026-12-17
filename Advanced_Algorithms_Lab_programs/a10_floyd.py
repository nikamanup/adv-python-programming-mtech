INF = float("inf")

def floyd(d):
    n = len(d)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d

n = int(input("Enter number of vertices: "))
print("Enter cost matrix (-1 for no edge):")
matrix = [[INF if x < 0 else x for x in map(int, input().split())] for _ in range(n)]
print("All-pairs shortest path matrix:")
for row in floyd(matrix):
    print("".join(f"{'INF' if x == INF else x:>5}" for x in row))
