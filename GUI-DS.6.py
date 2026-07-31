import tkinter as tk
from tkinter import messagebox

class PriorityQueue:
    def __init__(self, max_capacity):
        self.queue = []
        self.max_capacity = max_capacity

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) >= self.max_capacity

    def enqueue(self, item, priority):
        if self.is_full():
            return "Priority Queue is Full."

        self.queue.append((item, priority))
        self.queue.sort(key=lambda x: x[1])
        return f"Enqueued: {item} with Priority {priority}"

    def dequeue(self):
        if self.is_empty():
            return "Priority Queue is Empty."

        item = self.queue.pop(0)
        return f"Dequeued: {item[0]}"

    def traverse(self):
        if self.is_empty():
            return "Priority Queue is Empty."

        result = ""
        for item, priority in self.queue:
            result += f"Item: {item}   Priority: {priority}\n"
        return result

    def show_ascending(self):
        return self.traverse()

    def show_descending(self):
        if self.is_empty():
            return "Priority Queue is Empty."

        result = ""
        for item, priority in sorted(self.queue, key=lambda x: x[1], reverse=True):
            result += f"Item: {item}   Priority: {priority}\n"
        return result


pq = None

root = tk.Tk()
root.title("Priority Queue")
root.geometry("500x550")

tk.Label(root, text="Maximum Capacity").pack()

capacity_entry = tk.Entry(root)
capacity_entry.pack()


def create_queue():
    global pq
    try:
        cap = int(capacity_entry.get())
        if cap <= 0:
            messagebox.showerror("Error", "Capacity must be greater than 0")
            return

        pq = PriorityQueue(cap)
        output.delete(1.0, tk.END)
        output.insert(tk.END, "Priority Queue Created Successfully")

    except ValueError:
        messagebox.showerror("Error", "Enter Valid Capacity")


tk.Button(root, text="Create Queue", command=create_queue).pack(pady=5)

tk.Label(root, text="Item").pack()
item_entry = tk.Entry(root)
item_entry.pack()

tk.Label(root, text="Priority").pack()
priority_entry = tk.Entry(root)
priority_entry.pack()

output = tk.Text(root, height=12, width=55)
output.pack(pady=10)


def enqueue():
    if pq is None:
        messagebox.showerror("Error", "Create Queue First")
        return

    try:
        item = item_entry.get()
        priority = int(priority_entry.get())

        result = pq.enqueue(item, priority)

        output.delete(1.0, tk.END)
        output.insert(tk.END, result)

    except ValueError:
        messagebox.showerror("Error", "Priority must be Integer")


def dequeue():
    if pq:
        output.delete(1.0, tk.END)
        output.insert(tk.END, pq.dequeue())


def traverse():
    if pq:
        output.delete(1.0, tk.END)
        output.insert(tk.END, pq.traverse())


def check_empty():
    if pq:
        output.delete(1.0, tk.END)
        if pq.is_empty():
            output.insert(tk.END, "Priority Queue is Empty")
        else:
            output.insert(tk.END, "Priority Queue is Not Empty")


def check_full():
    if pq:
        output.delete(1.0, tk.END)
        if pq.is_full():
            output.insert(tk.END, "Priority Queue is Full")
        else:
            output.insert(tk.END, "Priority Queue is Not Full")


def ascending():
    if pq:
        output.delete(1.0, tk.END)
        output.insert(tk.END, pq.show_ascending())


def descending():
    if pq:
        output.delete(1.0, tk.END)
        output.insert(tk.END, pq.show_descending())


tk.Button(root, text="Enqueue", width=20, command=enqueue).pack()
tk.Button(root, text="Dequeue", width=20, command=dequeue).pack()
tk.Button(root, text="Traverse", width=20, command=traverse).pack()
tk.Button(root, text="Check Empty", width=20, command=check_empty).pack()
tk.Button(root, text="Check Full", width=20, command=check_full).pack()
tk.Button(root, text="Ascending Order", width=20, command=ascending).pack()
tk.Button(root, text="Descending Order", width=20, command=descending).pack()
tk.Button(root, text="Exit", width=20, command=root.destroy).pack(pady=5)

tk.Label(root, text="S126 - Sahil Yadav").pack(side="bottom", pady=5)

root.mainloop()
