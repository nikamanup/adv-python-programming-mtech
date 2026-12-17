def dynamic_programming(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if weights[i - 1] <= c:
                dp[i][c] = max(dp[i][c], values[i - 1] + dp[i - 1][c - weights[i - 1]])
    items, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            items.append(i)
            c -= weights[i - 1]
    return dp[n][capacity], items[::-1]

def greedy(weights, values, capacity):
    order = sorted(range(len(weights)), key=lambda i: values[i] / weights[i], reverse=True)
    total, items = 0, []
    for i in order:
        if weights[i] <= capacity:
            capacity -= weights[i]
            total += values[i]
            items.append(i + 1)
    return total, sorted(items)

n, capacity = map(int, input("Enter number of items and capacity: ").split())
weights, values = [], []
for i in range(n):
    w, v = map(int, input(f"Item {i + 1} (weight value): ").split())
    weights.append(w)
    values.append(v)
print("DP     : value = %d, items = %s" % dynamic_programming(weights, values, capacity))
print("Greedy : value = %d, items = %s" % greedy(weights, values, capacity))
