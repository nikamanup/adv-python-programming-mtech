# 0/1 Knapsack Problem
# (a) Dynamic Programming method  -> always gives the optimal answer
# (b) Greedy method               -> picks items by value/weight ratio; fast,
#                                    but NOT always optimal for 0/1 knapsack


# ---------------- (a) Dynamic Programming ----------------
def knapsack_dp(weights, values, capacity):
    n = len(weights)
    # dp[i][w] = best value using the first i items with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        wt, val = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                       # skip item i
            if wt <= w and dp[i - 1][w - wt] + val > dp[i][w]:
                dp[i][w] = dp[i - 1][w - wt] + val        # take item i

    # trace back which items were chosen
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i - 1)
            w -= weights[i - 1]
    chosen.reverse()
    return dp[n][capacity], chosen, dp


# ---------------- (b) Greedy ----------------
def knapsack_greedy(weights, values, capacity):
    order = sorted(range(len(weights)),
                   key=lambda i: values[i] / weights[i], reverse=True)
    total_value = 0
    remaining = capacity
    chosen = []
    for i in order:
        if weights[i] <= remaining:        # 0/1: take the whole item or nothing
            chosen.append(i)
            remaining -= weights[i]
            total_value += values[i]
    return total_value, sorted(chosen)


def print_dp_table(dp, capacity):
    print("\nDP table (rows = items considered, columns = capacity):")
    print("     " + "".join(f"{w:>5}" for w in range(capacity + 1)))
    for i, row in enumerate(dp):
        print(f"{i:>4} " + "".join(f"{x:>5}" for x in row))


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT_W = [10, 20, 30]
    DEFAULT_V = [60, 100, 120]
    DEFAULT_CAP = 50

    w_text = input(f"Enter item weights (Enter for {DEFAULT_W}): ").strip()
    weights = list(map(int, w_text.split())) if w_text else DEFAULT_W
    v_text = input(f"Enter item values  (Enter for {DEFAULT_V}): ").strip()
    values = list(map(int, v_text.split())) if v_text else DEFAULT_V
    c_text = input(f"Enter knapsack capacity (Enter for {DEFAULT_CAP}): ").strip()
    capacity = int(c_text) if c_text else DEFAULT_CAP

    if len(weights) != len(values):
        raise SystemExit("Number of weights and values must be the same")

    print("\nItem  Weight  Value  Value/Weight")
    for i, (w, v) in enumerate(zip(weights, values)):
        print(f"{i + 1:>4}  {w:>6}  {v:>5}  {v / w:>12.2f}")

    best, dp_items, dp = knapsack_dp(weights, values, capacity)
    if capacity <= 20 and len(weights) <= 15:   # keep the table readable
        print_dp_table(dp, capacity)
    print("\n(a) Dynamic Programming")
    print("    Items chosen :", [i + 1 for i in dp_items])
    print("    Total weight :", sum(weights[i] for i in dp_items))
    print("    Total value  :", best)

    g_value, g_items = knapsack_greedy(weights, values, capacity)
    print("\n(b) Greedy (by value/weight ratio)")
    print("    Items chosen :", [i + 1 for i in g_items])
    print("    Total weight :", sum(weights[i] for i in g_items))
    print("    Total value  :", g_value)

    if g_value < best:
        print(f"\nGreedy is {best - g_value} short of the optimum: "
              "greedy does not guarantee the best answer for 0/1 knapsack.")
    else:
        print("\nGreedy happened to find the optimal answer for this input.")
