import tkinter as tk
from tkinter import ttk
import heapq

# ---------------------------
# AVL Tree
# ---------------------------

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None


class AVLTree:
    def __init__(self):
        self.logs = []

    def insert(self, root, key):
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        balance = self.get_balance(root)

        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def left_rotate(self, z):
        y = z.right
        t2 = y.left

        y.left = z
        z.right = t2

        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        self.logs.append(f"Left Rotation on {z.key}")
        return y

    def right_rotate(self, z):
        y = z.left
        t3 = y.right

        y.right = z
        z.left = t3

        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        self.logs.append(f"Right Rotation on {z.key}")
        return y

    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def preorder(self, root, result):
        if root:
            result.append(str(root.key))
            self.preorder(root.left, result)
            self.preorder(root.right, result)


# ---------------------------
# Priority Queue
# ---------------------------

class TaskManager:
    def __init__(self):
        self.pq = []

    def add_task(self, priority, description):
        heapq.heappush(self.pq, (priority, description))

    def process(self):
        result = []
        while self.pq:
            p, t = heapq.heappop(self.pq)
            result.append(f"Priority {p} -> {t}")
        return result


# ---------------------------
# GUI
# ---------------------------

root = tk.Tk()
root.title("AVL Tree, Heap and Priority Queue")
root.geometry("700x650")

output = tk.Text(root, width=80, height=30)
output.pack(pady=10)

# ---------------- AVL ----------------

def run_avl():
    output.delete("1.0", tk.END)

    avl = AVLTree()
    node = None

    values = [20, 4, 15, 70, 50, 100, 80]

    output.insert(tk.END, "AVL Tree Insertion\n\n")

    for value in values:
        output.insert(tk.END, f"Inserting {value}\n")
        node = avl.insert(node, value)

    output.insert(tk.END, "\nRotations:\n")
    for log in avl.logs:
        output.insert(tk.END, log + "\n")

    preorder = []
    avl.preorder(node, preorder)

    output.insert(tk.END, "\nPreorder Traversal:\n")
    output.insert(tk.END, " ".join(preorder))


# ---------------- Heap ----------------

def run_heap():
    output.delete("1.0", tk.END)

    data = [9, 5, 6, 2, 3]

    min_heap = data.copy()
    heapq.heapify(min_heap)

    max_heap = [-x for x in data]
    heapq.heapify(max_heap)
    max_heap = [-x for x in max_heap]

    output.insert(tk.END, "Heap Demonstration\n\n")
    output.insert(tk.END, f"Original Data : {data}\n")
    output.insert(tk.END, f"Min Heap      : {min_heap}\n")
    output.insert(tk.END, f"Max Heap      : {max_heap}\n")


# ---------------- Priority Queue ----------------

def run_priority():
    output.delete("1.0", tk.END)

    manager = TaskManager()

    manager.add_task(2, "Low priority: Backup database")
    manager.add_task(1, "High priority: Handle emergency patient")
    manager.add_task(3, "Medium priority: Run diagnostics")

    output.insert(tk.END, "Priority Queue\n\n")

    for task in manager.process():
        output.insert(tk.END, task + "\n")


# ---------------- Buttons ----------------

frame = tk.Frame(root)
frame.pack()

ttk.Button(frame, text="AVL Tree", command=run_avl).grid(row=0, column=0, padx=10)

ttk.Button(frame, text="Heap", command=run_heap).grid(row=0, column=1, padx=10)

ttk.Button(frame, text="Priority Queue", command=run_priority).grid(row=0, column=2, padx=10)

ttk.Button(frame, text="Exit", command=root.destroy).grid(row=0, column=3, padx=10)

root.mainloop()
