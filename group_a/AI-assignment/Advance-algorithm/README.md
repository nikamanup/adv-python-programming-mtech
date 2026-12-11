# Advanced Algorithms – Laboratory Experiments (Python)

Python solutions for all **Group A** (10) and **Group B** (5) laboratory experiments.

- **No packages to install.** Everything uses only the Python standard library.
- The GUI programs use **tkinter**, which ships with Python on Windows and macOS (python.org installer).
  On Linux, install it with `sudo apt install python3-tk`.
- Tested with **Python 3.10+**. Check your version with `python3 --version`.

## Folder structure

```
Advance-algorithm/
├── README.md
├── group_a/                              # console programs
│   ├── 01_searching_methods.py           # Linear & Binary search (recursive + non-recursive)
│   ├── 02_sorting_methods.py             # Bubble, Insertion, Quick, Merge, Heap, Radix, Tree sort
│   ├── 03_btree.py                       # B-tree insertion & search
│   ├── 04_binary_search_tree.py          # BST construct, search, delete
│   ├── 05_tree_traversals.py             # Pre/In/Post order (recursive + non-recursive)
│   ├── 06_bfs_dfs.py                     # BFS & DFS on a graph
│   ├── 07_knapsack.py                    # 0/1 Knapsack: DP and Greedy
│   ├── 08_kruskal_mst.py                 # MST with Kruskal's algorithm
│   ├── 09_prim_mst.py                    # MST with Prim's algorithm
│   └── 10_floyd_warshall.py              # All-pairs shortest paths (Floyd)
└── group_b/                              # mini projects
    ├── 01_library_management_bst.py      # Library system on a BST (console)
    ├── 02_graph_traversal_visualizer.py  # BFS/DFS visualizer (GUI)
    ├── 03_route_planner_floyd.py         # City route planner (GUI)
    ├── 04_inventory_optimizer_knapsack.py# Warehouse truck-loading optimizer (GUI / CLI)
    └── 05_sorting_visualizer.py          # Sorting animation tool (GUI)
```

## How to run

Open a terminal **in this folder** (`Advance-algorithm`) and run any program with `python3`
(on Windows use `python` or `py` instead of `python3`):

```bash
cd group_a/AI-assignment/Advance-algorithm      # from the repository root
python3 group_a/01_searching_methods.py
```

## How to read the input formats

Each program below has an **Input format** table listing every prompt in the order it appears.

- **Separator** tells you how to split several values on one line. Most programs use
  **spaces**: `5 3 9 1 7`, not `5,3,9,1,7`.
- **(Enter = sample)** means you can press **Enter** without typing anything to use built-in
  sample data. Programs A3–A10 and all of Group B have sample data. **A1 and A2 do not:**
  you must type the values.
- Each program also has an **Example session**: the exact lines to type, one per prompt, ready
  to copy.
- Typing something in the wrong format (letters where a number is expected, a missing value)
  stops the program with a Python error. Just run it again.

### Quick reference

| Program | What you type | One-line example |
|---|---|---|
| A1 Searching | integers, then the key | `5 3 9 1 7` then `9` |
| A2 Sorting | integers | `5 -3 9 1 7 0` |
| A3 B-tree | degree `t`, then keys | `3` then `10 20 5 6 12` |
| A4 BST | integers | `50 30 70 20 40` |
| A5 Traversals | level-order values, `N` = empty | `1 2 3 4 5 N 6` |
| A6 BFS/DFS | vertices, edges `u-v`, y/N, start | `A B C` / `A-B B-C` / `n` / `A` |
| A7 Knapsack | weights, values, capacity | `10 20 30` / `60 100 120` / `50` |
| A8 Kruskal | n, edges `u-v-w` | `4` / `0-1-1 1-2-2 2-3-3 0-3-4` |
| A9 Prim | n, n matrix rows (0 = no edge) | `3` / `0 2 4` / `2 0 1` / `4 1 0` |
| A10 Floyd | n, n matrix rows (`INF` = no edge) | `3` / `0 4 INF` / `INF 0 1` / `2 INF 0` |
| B1 Library | menu number, then book fields | `1` / ISBN / title / author / year |
| B2 Graph GUI | adjacency list `A: B C` or 0/1 matrix | `A: B C` |
| B3 Route GUI | choose from drop-downs / click map | – |
| B4 Inventory | item name, weight, value, qty; capacity | `Laptop`, `3`, `55000`, `2`; `100` |
| B5 Sorting GUI | integers, spaces or commas | `38 27 43 3 9 82 10` |

---

## Group A

| # | Experiment | Command |
|---|---|---|
| 1 | Searching (Linear, Binary) | `python3 group_a/01_searching_methods.py` |
| 2 | Sorting (7 methods) | `python3 group_a/02_sorting_methods.py` |
| 3 | B-tree insert & search | `python3 group_a/03_btree.py` |
| 4 | Binary search tree | `python3 group_a/04_binary_search_tree.py` |
| 5 | Tree traversals | `python3 group_a/05_tree_traversals.py` |
| 6 | BFS & DFS | `python3 group_a/06_bfs_dfs.py` |
| 7 | 0/1 Knapsack (DP & Greedy) | `python3 group_a/07_knapsack.py` |
| 8 | Kruskal's MST | `python3 group_a/08_kruskal_mst.py` |
| 9 | Prim's MST | `python3 group_a/09_prim_mst.py` |
| 10 | Floyd's all-pairs shortest paths | `python3 group_a/10_floyd_warshall.py` |

### A1. Searching methods – `01_searching_methods.py`
Linear search and binary search, each written **recursively** and **non-recursively**.
Binary search runs on a sorted copy of the list.

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter the elements separated by space:` | integers | space | Any order. Negatives allowed. **Required**, no sample. |
| `Enter the element to search:` | one integer | – | The value to look for. |

**Example session**
```
5 3 9 1 7
9
```
Output: the index where each method found the key, or "Element not found".

### A2. Sorting methods – `02_sorting_methods.py`
Bubble, Insertion, Quick, Merge, Heap, Radix and Binary tree sort.

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter the elements separated by space:` | integers | space | Negatives and duplicates allowed. Decimals are **not** allowed (radix sort needs integers). **Required**, no sample. |

**Example session**
```
5 -3 9 1 7 0
```
Output: the sorted list from each of the 7 methods.

### A3. B-tree – `03_btree.py`
*(The lab sheet says Java for this one. It is written in Python like the rest.)*

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter minimum degree t` | one integer ≥ 2 | – | Each node holds at most `2t-1` keys. **Enter = 3.** |
| `Enter keys to insert` | integers | space | **Enter = `10 20 5 6 12 30 7 17 3 25 40 1`.** |
| `Enter choice:` | `1`, `2`, `3` or `4` | – | 1 = insert, 2 = search, 3 = display, 4 = exit |
| `Key to insert:` / `Key to search:` | one integer | – | Asked after choice 1 or 2. |

**Example session** (t = 2, insert 6 keys, search 12, search 99, exit)
```
2
10 20 5 6 12 30
2
12
2
99
4
```

### A4. Binary search tree – `04_binary_search_tree.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter elements` | integers | space | Inserted in the order typed. The first number becomes the root. Duplicates are ignored. **Enter = `50 30 70 20 40 60 80 35 45 65`.** |
| `Enter choice:` | `1`–`5` | – | 1 = insert, 2 = search, 3 = delete, 4 = display, 5 = exit |
| `Element to insert/search/delete:` | one integer | – | Asked after choices 1, 2 or 3. |

**Example session** (sample tree, search 45, delete 30, which has two children, then exit)
```

2
45
3
30
5
```
(The first line is empty: press Enter to use the sample tree.)

### A5. Tree traversals – `05_tree_traversals.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter tree in level order, N for empty` | node values | space | List nodes **level by level, left to right**. Write `N` for a missing child. Values can be numbers or letters. **Enter = `1 2 3 4 5 N 6 N N 7 8`.** |

How level order works: the children of each node are listed in pairs (left, right), in the same
order the nodes were listed.
```
Input: 1 2 3 4 5 N 6             Tree:        1
                                            /   \
 1        -> root                          2     3
 2 3      -> children of 1                / \     \
 4 5      -> children of 2               4   5     6
 N 6      -> children of 3 (no left)
```

**Example session**
```
A B C D E N F
```
Output: preorder, inorder and postorder, each computed recursively and non-recursively.

### A6. BFS & DFS – `06_bfs_dfs.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter vertices` | vertex names | space | Any names without spaces or `-` (`A`, `1`, `Pune`). **Enter = `A B C D E F G`.** |
| `Enter edges as u-v` | edges | space between edges, `-` inside an edge | `A-B` means an edge from A to B. **Enter = `A-B A-C B-D B-E C-F E-G F-G`.** |
| `Is the graph directed? (y/N):` | `y` or `n` | – | **Enter = n (undirected).** If directed, `A-B` means A → B only. |
| `Enter start vertex` | one vertex name | – | Must be one of the vertices. **Enter = first vertex.** |

**Example session**
```
1 2 3 4 5
1-2 1-3 2-4 3-5 4-5
n
1
```

### A7. 0/1 Knapsack – `07_knapsack.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter item weights` | positive integers (> 0) | space | One weight per item. **Enter = `10 20 30`.** |
| `Enter item values` | integers | space | **Same count as the weights**, in the same item order. **Enter = `60 100 120`.** |
| `Enter knapsack capacity` | positive integer | – | **Enter = `50`.** The DP table is printed only when capacity ≤ 20. |

Item 1 is the first weight together with the first value, item 2 the second of each, and so on.

**Example session** (4 items, capacity 8; the DP table is shown)
```
2 3 4 5
3 4 5 6
8
```

### A8. Kruskal's MST – `08_kruskal_mst.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter number of vertices` | integer `n` | – | Vertices are numbered `0` to `n-1`. **Enter = 6.** |
| `Enter edges as u-v-weight` | edges | space between edges, `-` inside an edge | `0-1-4` means an edge between 0 and 1 with weight 4. Weights must be **non-negative integers**. The graph must be **connected**. **Enter = sample 6-vertex graph.** |

**Example session**
```
4
0-1-10 0-2-6 0-3-5 1-3-15 2-3-4
```
Output: each edge considered (added or rejected), the MST edges, and the minimum cost (19).

### A9. Prim's MST – `09_prim_mst.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter number of vertices` | integer `n` | – | **Enter = use the sample 5×5 graph** (the next prompts are skipped). |
| `Row 0:` … `Row n-1:` | `n` integers per row | space | The cost adjacency matrix. `0` = no edge. It must be **symmetric** (row i column j = row j column i), with 0 on the diagonal. |
| `Enter start vertex` | integer `0`…`n-1` | – | **Enter = 0.** |

**Example session** (4 vertices)
```
4
0 1 3 0
1 0 1 4
3 1 0 2
0 4 2 0
0
```
Output: the edges in the order they are added, then the MST (cost 4).

### A10. Floyd's algorithm – `10_floyd_warshall.py`

**Input format**

| Prompt | Type | Separator | Rules |
|---|---|---|---|
| `Enter number of vertices` | integer `n` | – | **Enter = use the sample 4×4 graph** (the next prompts are skipped). |
| `Row 0:` … `Row n-1:` | `n` values per row | space | Each value is the weight of the edge from row i to column j. Write `INF` (or `I` or `-`) for no direct edge. Use 0 on the diagonal. The graph may be **directed**. Negative weights are allowed; negative cycles are reported as an error. |

**Example session** (3 vertices, directed)
```
3
0 4 INF
INF 0 1
2 INF 0
```
Output: the shortest-distance matrix and the path for every pair, e.g. `0 to 2: distance 5  path 0 -> 1 -> 2`.

---

## Group B

| # | Project | Command | Type |
|---|---|---|---|
| 1 | Library management (BST) | `python3 group_b/01_library_management_bst.py` | Console menu |
| 2 | BFS / DFS visualizer | `python3 group_b/02_graph_traversal_visualizer.py` | GUI |
| 3 | City route planner (Floyd) | `python3 group_b/03_route_planner_floyd.py` | GUI |
| 4 | Inventory optimizer (Knapsack) | `python3 group_b/04_inventory_optimizer_knapsack.py` | GUI (`--cli` for text mode) |
| 5 | Sorting visualizer | `python3 group_b/05_sorting_visualizer.py` | GUI |

### B1. Library management system – `01_library_management_bst.py`
Books are stored in **two BSTs**: one keyed by ISBN and one by title. Both kinds of search are
therefore a binary search down a tree. The first run creates 7 sample books. Changes are saved to
`group_b/library_books.json` and loaded again next time. Delete that file to start over.

**Input format** (menu-driven: type the option number, then answer its prompts)

| Menu option | Prompts | Format / rules |
|---|---|---|
| `1` Insert a new book | `ISBN`, `Title`, `Author`, `Year` | ISBN: any text without spaces, **unique**, required (e.g. `9781593279288`). Title: free text, required. Author: free text. Year: a number such as `2019`. |
| `2` Search by ISBN | `ISBN to search` | The exact ISBN. |
| `3` Search by title (exact) | `Title to search` | The full title. Case does not matter: `fluent python` finds "Fluent Python". |
| `4` Search by title prefix | `Title starts with` | The start of a title, e.g. `py` finds "Python Crash Course". |
| `5` Delete a book | `ISBN to delete` | The exact ISBN. |
| `6` / `7` List sorted by ISBN / title | – | – |
| `8` Tree statistics | – | – |
| `9` Exit | – | – |

**Example session** (add a book, find it by title, delete it, exit)
```
1
9781617292231
Grokking Algorithms
Aditya Bhargava
2016
3
grokking algorithms
5
9781617292231
9
```

### B2. Graph traversal visualizer – `02_graph_traversal_visualizer.py`
Type the graph in the text box on the left, click **Load graph**, choose **BFS** or **DFS** and a
start vertex, then click **▶ Run** (animate) or **Step** (one move at a time).

**Input format: Adjacency list** (choose "Adjacency list")
- One vertex per line: `Vertex: neighbour neighbour ...`
- Neighbours are separated by spaces or commas. A vertex with no neighbours is written `D:`.
- If **Directed** is unticked, `A: B` also adds the edge B to A, so each edge needs to be written
  only once.
```
A: B C
B: D E
C: F
E: G
F: G
```

**Input format: Adjacency matrix** (choose "Adjacency matrix")
- An optional **first row of labels**, then one row per vertex. Each row may start with its label.
- `1` (or any non-zero number) = edge, `0` = no edge. The matrix must be square (n × n).
- A symmetric matrix draws an undirected graph. A non-symmetric one draws arrows (directed).
- Without a label row, the vertices are named `0, 1, 2, …`.
```
  A B C D
A 0 1 1 0
B 1 0 0 1
C 1 0 0 1
D 0 1 1 0
```
or, without labels:
```
0 1 1 0
1 0 0 1
1 0 0 1
0 1 1 0
```
Colours: red = current vertex, yellow = in the queue or stack, green = visited, thick blue = tree
edge. `#1, #2, …` above each vertex is its visit order.

### B3. City route planner – `03_route_planner_floyd.py`
The program includes a sample city map with 12 landmarks and 21 two-way roads (distances in km).
Floyd's algorithm computes the shortest paths between all pairs once.

**Input format** (no typing needed except the road distance)

| Control | How to use it |
|---|---|
| **Start point** / **Destination** drop-downs | Choose a landmark. The route updates at once. |
| Click on the map | The first click sets the start and the second click sets the destination. |
| **⇄ Swap** | Swaps the start and destination. |
| **Edit roads**: two drop-downs and **Distance (km)** | Choose two different landmarks. Distance is a positive number; decimals are allowed (e.g. `4` or `2.5`). Click **Add / update road** to create or change the road, or **Close road** to remove it (no distance needed). |
| **Show distance table** | Opens the full all-pairs distance matrix. |

### B4. Warehouse inventory optimizer – `04_inventory_optimizer_knapsack.py`
The 0/1 Knapsack DP chooses the most valuable set of items that fits in the truck. Each unit in
stock is a separate 0/1 choice. The greedy (value/kg) plan is shown alongside for comparison.

**Input format: GUI** (fields under the inventory table)

| Field | Type | Rules |
|---|---|---|
| Name | text | Required, e.g. `Office Desk`. |
| Weight | positive integer | Weight of **one** unit in kg, e.g. `25`. |
| Value | integer ≥ 0 | Value of **one** unit in Rs., e.g. `15000`. |
| Qty | positive integer | Units in stock (each can be loaded or not). Default 1. |
| Truck capacity (kg) | positive integer | e.g. `100`. Keep it reasonable (up to about 100000) so the DP stays fast. |

Click **Add item** after filling the four item fields, and **Optimize load** after setting the
capacity. To remove items, select rows in the table (Ctrl/Cmd-click to select several) and click
**Remove selected**.

**Input format: text mode** (`python3 group_b/04_inventory_optimizer_knapsack.py --cli`)

| Prompt | Format | Rules |
|---|---|---|
| `Add item as name,weight,value,qty` | `name,weight,value,qty` | Comma-separated, 4 fields, no commas inside the name. Repeat to add more items; **press Enter on an empty line** to finish. |
| `Truck capacity in kg` | integer | **Enter = 100.** |

**Example session (text mode)**
```
Office Desk,25,15000,2
Projector,6,30000,1

80
```

### B5. Sorting visualizer – `05_sorting_visualizer.py`

**Input format**

| Control | Format / rules |
|---|---|
| **Algorithm** drop-down | Bubble, Selection, Insertion, Quick, Merge, Heap or Radix. |
| **Numbers** box | **2 to 60 whole numbers**, separated by spaces or commas: `38 27 43 3 9 82 10` or `38,27,43,3`. Negatives are allowed except for **Radix**, which needs non-negative numbers. Click **Use input** after typing. |
| **Random** | Fills the box with 16 random numbers (5–99). |
| **▶ Play / ⏸ Pause / Step ▸ / Reset** | Animate, pause, advance one step, or start again. |
| **Speed** slider | Drag right for faster. |

Bar colours: yellow = being compared, red = swapped or written, purple = pivot or key,
green = in its final position. The text under the bars explains every step.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `ValueError: invalid literal for int()` | You typed a letter or comma where integers separated by spaces were expected. Check the **Input format** table for that program. |
| `ZeroDivisionError` in A7 | An item weight was 0. Weights must be greater than 0. |
| `Graph is not connected` in A8/A9 | Add edges so every vertex can be reached. A spanning tree needs a connected graph. |
| `ModuleNotFoundError: No module named 'tkinter'` | Linux: `sudo apt install python3-tk`. macOS with Homebrew: `brew install python-tk`. |
| `python3: command not found` (Windows) | Use `python` or `py` instead. |
| GUI window opens behind other windows (macOS) | Click the Python icon in the Dock. |
| Library shows old data | Delete `group_b/library_books.json`. |
