# Sorting Algorithm Visualizer - tkinter GUI
#
# * Choose an algorithm: Bubble, Selection, Insertion, Quick, Merge, Heap, Radix.
# * Type your own numbers or generate a random array.
# * Play / Pause, single Step, and a speed slider.
# * Bars are coloured: yellow = comparing, red = swapping / writing,
#   purple = pivot, green = in final position. Each step is explained in text.
#
# Every algorithm is a generator that yields one "step" at a time:
#   (array_snapshot, {index: colour_role}, message)

import random
import tkinter as tk
from tkinter import messagebox, ttk

ROLE_COLORS = {
    "default": "#8ecae6",
    "compare": "#ffb703",
    "swap": "#e63946",
    "pivot": "#9b5de5",
    "sorted": "#2a9d8f",
}


# ---------------- Algorithms as step generators ----------------
def bubble_sort(a):
    n = len(a)
    done = set()
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            yield a, {j: "compare", j + 1: "compare", **dict.fromkeys(done, "sorted")}, \
                f"Compare a[{j}]={a[j]} and a[{j + 1}]={a[j + 1]}"
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
                yield a, {j: "swap", j + 1: "swap", **dict.fromkeys(done, "sorted")}, \
                    f"{a[j + 1]} > {a[j]}: swap them"
        done.add(n - 1 - i)
        if not swapped:
            yield a, {}, "No swaps in this pass: the array is sorted"
            return


def selection_sort(a):
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            yield a, {**{k: "sorted" for k in range(i)}, m: "pivot", j: "compare"}, \
                f"Current minimum a[{m}]={a[m]}, compare with a[{j}]={a[j]}"
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            yield a, {**{k: "sorted" for k in range(i)}, i: "swap", m: "swap"}, \
                f"Place minimum {a[i]} at index {i}"


def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        yield a, {i: "pivot"}, f"Insert key {key} into the sorted part a[0..{i - 1}]"
        while j >= 0 and a[j] > key:
            yield a, {j: "compare", j + 1: "pivot"}, f"{a[j]} > {key}: shift {a[j]} right"
            a[j + 1] = a[j]
            a[j] = key
            yield a, {j: "swap", j + 1: "swap"}, f"Shifted; key {key} moves to index {j}"
            j -= 1
        yield a, {j + 1: "sorted"}, f"Key {key} placed at index {j + 1}"


def quick_sort(a):
    final = set()

    def qs(lo, hi):
        if lo > hi:
            return
        if lo == hi:
            final.add(lo)
            return
        pivot = a[hi]
        i = lo - 1
        yield a, {hi: "pivot", **dict.fromkeys(final, "sorted")}, \
            f"Partition a[{lo}..{hi}] around pivot {pivot}"
        for j in range(lo, hi):
            yield a, {hi: "pivot", j: "compare", **dict.fromkeys(final, "sorted")}, \
                f"Is {a[j]} <= pivot {pivot}?"
            if a[j] <= pivot:
                i += 1
                if i != j:
                    a[i], a[j] = a[j], a[i]
                    yield a, {hi: "pivot", i: "swap", j: "swap", **dict.fromkeys(final, "sorted")}, \
                        f"Yes: swap {a[j]} and {a[i]}"
        a[i + 1], a[hi] = a[hi], a[i + 1]
        final.add(i + 1)
        yield a, {i + 1: "sorted", **dict.fromkeys(final, "sorted")}, \
            f"Pivot {pivot} placed at its final index {i + 1}"
        yield from qs(lo, i)
        yield from qs(i + 2, hi)

    yield from qs(0, len(a) - 1)


def merge_sort(a):
    def ms(lo, hi):
        if hi - lo < 1:
            return
        mid = (lo + hi) // 2
        yield from ms(lo, mid)
        yield from ms(mid + 1, hi)
        left, right = a[lo:mid + 1], a[mid + 1:hi + 1]
        yield a, {k: "compare" for k in range(lo, hi + 1)}, \
            f"Merge {left} and {right}"
        i = j = 0
        k = lo
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                a[k] = left[i]
                i += 1
            else:
                a[k] = right[j]
                j += 1
            yield a, {k: "swap"}, f"Write {a[k]} to index {k}"
            k += 1
        for v in left[i:] + right[j:]:
            a[k] = v
            yield a, {k: "swap"}, f"Copy remaining {v} to index {k}"
            k += 1

    yield from ms(0, len(a) - 1)


def heap_sort(a):
    n = len(a)

    def heapify(size, i, done):
        while True:
            largest, l, r = i, 2 * i + 1, 2 * i + 2
            if l < size and a[l] > a[largest]:
                largest = l
            if r < size and a[r] > a[largest]:
                largest = r
            roles = {i: "pivot", **dict.fromkeys(done, "sorted")}
            if l < size:
                roles[l] = "compare"
            if r < size:
                roles[r] = "compare"
            yield a, roles, f"Heapify at index {i}: compare with children"
            if largest == i:
                return
            a[i], a[largest] = a[largest], a[i]
            yield a, {i: "swap", largest: "swap", **dict.fromkeys(done, "sorted")}, \
                f"Swap {a[largest]} down, {a[i]} up"
            i = largest

    yield a, {}, "Build a max-heap"
    for i in range(n // 2 - 1, -1, -1):
        yield from heapify(n, i, set())
    done = set()
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        done.add(end)
        yield a, {0: "swap", end: "sorted", **dict.fromkeys(done, "sorted")}, \
            f"Move max {a[end]} to index {end}"
        yield from heapify(end, 0, done)


def radix_sort(a):
    if any(x < 0 for x in a):
        yield a, {}, "Radix sort demo supports non-negative numbers only"
        return
    if not a:
        return
    exp = 1
    while max(a) // exp > 0:
        buckets = [[] for _ in range(10)]
        for i, x in enumerate(a):
            buckets[(x // exp) % 10].append(x)
            yield a, {i: "compare"}, f"Digit at place {exp} of {x} is {(x // exp) % 10}"
        k = 0
        for d, bucket in enumerate(buckets):
            for x in bucket:
                a[k] = x
                yield a, {k: "swap"}, f"Collect bucket {d}: write {x} to index {k}"
                k += 1
        exp *= 10


ALGORITHMS = {
    "Bubble Sort": (bubble_sort, "O(n²)"),
    "Selection Sort": (selection_sort, "O(n²)"),
    "Insertion Sort": (insertion_sort, "O(n²)"),
    "Quick Sort": (quick_sort, "O(n log n) avg, O(n²) worst"),
    "Merge Sort": (merge_sort, "O(n log n)"),
    "Heap Sort": (heap_sort, "O(n log n)"),
    "Radix Sort": (radix_sort, "O(d·(n+10))"),
}


# ---------------- GUI ----------------
class SortVisualizer:
    def __init__(self, root):
        self.root = root
        root.title("Sorting Algorithm Visualizer")
        root.geometry("1100x620")
        self.array = []
        self.steps = None
        self.running = False
        self.step_count = 0

        top = ttk.Frame(root, padding=10)
        top.pack(fill="x")
        ttk.Label(top, text="Algorithm:").pack(side="left")
        self.algo = ttk.Combobox(top, values=list(ALGORITHMS), state="readonly", width=16)
        self.algo.set("Bubble Sort")
        self.algo.pack(side="left", padx=(4, 12))
        self.algo.bind("<<ComboboxSelected>>", lambda e: self.reset())

        ttk.Label(top, text="Numbers:").pack(side="left")
        self.entry = ttk.Entry(top, width=40)
        self.entry.pack(side="left", padx=4)
        ttk.Button(top, text="Use input", command=self.use_input).pack(side="left")
        ttk.Button(top, text="Random", command=self.randomize).pack(side="left", padx=4)

        ctrl = ttk.Frame(root, padding=(10, 0))
        ctrl.pack(fill="x")
        ttk.Button(ctrl, text="▶ Play", command=self.play).pack(side="left")
        ttk.Button(ctrl, text="⏸ Pause", command=self.pause).pack(side="left", padx=4)
        ttk.Button(ctrl, text="Step ▸", command=self.step).pack(side="left")
        ttk.Button(ctrl, text="Reset", command=self.reset).pack(side="left", padx=4)
        ttk.Label(ctrl, text="   Speed:").pack(side="left")
        self.speed = tk.IntVar(value=300)
        ttk.Scale(ctrl, from_=1000, to=10, variable=self.speed, length=200,
                  orient="horizontal").pack(side="left", padx=4)
        self.info = ttk.Label(ctrl, text="")
        self.info.pack(side="right")

        self.canvas = tk.Canvas(root, bg="white", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=6)
        self.canvas.bind("<Configure>", lambda e: self.draw(self.array, {}))
        self.message = ttk.Label(root, text="", font=("", 13), padding=(10, 0, 10, 10))
        self.message.pack(fill="x")

        self.randomize()

    def use_input(self):
        try:
            values = [int(x) for x in self.entry.get().replace(",", " ").split()]
        except ValueError:
            messagebox.showerror("Invalid input", "Enter whole numbers separated by spaces or commas")
            return
        if not 2 <= len(values) <= 60:
            messagebox.showerror("Invalid input", "Enter between 2 and 60 numbers")
            return
        self.original = values
        self.reset()

    def randomize(self):
        self.original = [random.randint(5, 99) for _ in range(16)]
        self.entry.delete(0, "end")
        self.entry.insert(0, " ".join(map(str, self.original)))
        self.reset()

    def reset(self):
        self.running = False
        self.array = list(self.original)
        self.steps = None
        self.step_count = 0
        name = self.algo.get()
        self.info.config(text=f"{name}  |  Time complexity: {ALGORITHMS[name][1]}")
        self.message.config(text="Press Play to animate, or Step to go one step at a time.")
        self.draw(self.array, {})

    def draw(self, arr, roles):
        c = self.canvas
        c.delete("all")
        if not arr:
            return
        w, h = c.winfo_width() or 1000, c.winfo_height() or 450
        n = len(arr)
        lo, hi = min(min(arr), 0), max(max(arr), 1)
        span = hi - lo or 1
        bar_w = w / n
        zero_y = h - 25 - (0 - lo) / span * (h - 50)
        for i, v in enumerate(arr):
            x0 = i * bar_w + 2
            y = h - 25 - (v - lo) / span * (h - 50)
            color = ROLE_COLORS[roles.get(i, "default")]
            c.create_rectangle(x0, min(y, zero_y), x0 + bar_w - 4, max(y, zero_y),
                               fill=color, outline="")
            if bar_w > 18:
                c.create_text(x0 + (bar_w - 4) / 2, min(y, zero_y) - 9, text=str(v),
                              font=("", 9))
                c.create_text(x0 + (bar_w - 4) / 2, h - 10, text=str(i), font=("", 8),
                              fill="#999")

    def step(self):
        if self.steps is None:
            self.array = list(self.original)
            self.steps = ALGORITHMS[self.algo.get()][0](self.array)
        try:
            arr, roles, msg = next(self.steps)
        except StopIteration:
            self.running = False
            if self.array != sorted(self.array):  # e.g. Radix Sort refused negative numbers
                self.draw(self.array, {})
                self.message.config(text="Radix Sort needs non-negative numbers. "
                                         "Remove the negative values or choose another algorithm.")
                return False
            self.draw(self.array, dict.fromkeys(range(len(self.array)), "sorted"))
            self.message.config(text=f"Done in {self.step_count} steps. Sorted: {self.array}")
            return False
        self.step_count += 1
        self.draw(arr, roles)
        self.message.config(text=f"Step {self.step_count}: {msg}")
        return True

    def play(self):
        if not self.running:
            self.running = True
            self.tick()

    def pause(self):
        self.running = False

    def tick(self):
        if self.running and self.step():
            self.root.after(int(self.speed.get()), self.tick)


if __name__ == "__main__":
    root = tk.Tk()
    SortVisualizer(root)
    root.mainloop()
