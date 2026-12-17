import tkinter as tk
from tkinter import ttk

# Each algorithm is a generator that yields (indices being touched) after a step
def bubble(a):
    for i in range(len(a) - 1):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                yield (j, j + 1)

def insertion(a):
    for i in range(1, len(a)):
        j = i
        while j > 0 and a[j - 1] > a[j]:
            a[j - 1], a[j] = a[j], a[j - 1]
            yield (j - 1, j)
            j -= 1

def quick(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo >= hi:
        return
    pivot, i = a[hi], lo
    for j in range(lo, hi):
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            yield (i, j)
            i += 1
    a[i], a[hi] = a[hi], a[i]
    yield (i, hi)
    yield from quick(a, lo, i - 1)
    yield from quick(a, i + 1, hi)

def merge(a, lo=0, hi=None):
    hi = len(a) - 1 if hi is None else hi
    if lo >= hi:
        return
    mid = (lo + hi) // 2
    yield from merge(a, lo, mid)
    yield from merge(a, mid + 1, hi)
    left, right = a[lo:mid + 1], a[mid + 1:hi + 1]
    i = j = 0
    for k in range(lo, hi + 1):
        if j >= len(right) or (i < len(left) and left[i] <= right[j]):
            a[k], i = left[i], i + 1
        else:
            a[k], j = right[j], j + 1
        yield (k,)

def heap(a):
    def sift(i, n):
        while 2 * i + 1 < n:
            c = 2 * i + 1
            if c + 1 < n and a[c + 1] > a[c]:
                c += 1
            if a[i] >= a[c]:
                return
            a[i], a[c] = a[c], a[i]
            yield (i, c)
            i = c
    for i in range(len(a) // 2 - 1, -1, -1):
        yield from sift(i, len(a))
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        yield (0, end)
        yield from sift(0, end)

ALGOS = {"Bubble Sort": bubble, "Insertion Sort": insertion, "Quick Sort": quick,
         "Merge Sort": merge, "Heap Sort": heap}

class App:
    def __init__(self, root):
        self.root, self.job = root, None
        root.title("Sorting Visualizer")
        top = tk.Frame(root)
        top.pack(pady=6)
        self.algo = ttk.Combobox(top, values=list(ALGOS), state="readonly", width=14)
        self.algo.set("Bubble Sort")
        self.algo.pack(side="left")
        self.entry = tk.Entry(top, width=30)
        self.entry.insert(0, "50 20 90 10 70 40 80 30 60")
        self.entry.pack(side="left", padx=6)
        tk.Button(top, text="Sort", command=self.start).pack(side="left")
        self.canvas = tk.Canvas(root, width=560, height=300, bg="white")
        self.canvas.pack()
        self.status = tk.Label(root, font=("Arial", 11, "bold"))
        self.status.pack(pady=6)

    def draw(self, a, active=()):
        c = self.canvas
        c.delete("all")
        w = 540 / len(a)
        top = max(max(a), 1)
        for i, v in enumerate(a):
            x = 10 + i * w
            h = 250 * v / top
            c.create_rectangle(x, 285 - h, x + w - 4, 285, fill="red" if i in active else "steelblue")
            c.create_text(x + w / 2, 275 - h, text=str(v))

    def start(self):
        if self.job:
            self.root.after_cancel(self.job)
        try:
            a = [int(x) for x in self.entry.get().split()]
            if not a or min(a) < 0:
                raise ValueError
        except ValueError:
            self.status.config(text="Enter non-negative integers separated by spaces")
            return
        self.draw(a)
        self.step(a, ALGOS[self.algo.get()](a), 0)

    def step(self, a, gen, count):
        try:
            active = next(gen)
        except StopIteration:
            self.draw(a)
            self.status.config(text=f"Sorted in {count} steps: {a}")
            return
        self.draw(a, active)
        self.status.config(text=f"Step {count + 1}")
        self.job = self.root.after(300, self.step, a, gen, count + 1)

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
