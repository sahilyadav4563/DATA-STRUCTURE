import tkinter as tk
from tkinter import messagebox


class Queue:
    def __init__(self, max_size):
        self.queue = []
        self.max_size = max_size

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.max_size

    def enqueue(self, item):
        if self.is_full():
            return False
        self.queue.append(item)
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        return self.queue.pop(0)

    def peek(self):
        if self.is_empty():
            return None
        return self.queue[0]


# ---------------- GUI ---------------- #

def create_queue():
    global q
    try:
        size = int(size_entry.get())
        q = Queue(size)
        messagebox.showinfo("Success", f"Queue of size {size} created.")
        update_display()
    except:
        messagebox.showerror("Error", "Enter a valid queue size.")


def enqueue_item():
    if q is None:
        messagebox.showerror("Error", "Create Queue First!")
        return

    item = item_entry.get()

    if item == "":
        messagebox.showerror("Error", "Enter an item.")
        return

    if q.enqueue(item):
        messagebox.showinfo("Success", f"{item} Enqueued")
        item_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Queue Full", "Queue is Full!")

    update_display()


def dequeue_item():
    if q is None:
        messagebox.showerror("Error", "Create Queue First!")
        return

    item = q.dequeue()

    if item is None:
        messagebox.showwarning("Queue Empty", "Queue is Empty!")
    else:
        messagebox.showinfo("Dequeued", f"{item} Removed")

    update_display()


def peek_item():
    if q is None:
        messagebox.showerror("Error", "Create Queue First!")
        return

    item = q.peek()

    if item is None:
        messagebox.showwarning("Queue Empty", "Queue is Empty!")
    else:
        messagebox.showinfo("Front Item", item)


def check_empty():
    if q is None:
        messagebox.showerror("Error", "Create Queue First!")
        return

    if q.is_empty():
        messagebox.showinfo("Queue", "Queue is Empty")
    else:
        messagebox.showinfo("Queue", "Queue is Not Empty")


def check_full():
    if q is None:
        messagebox.showerror("Error", "Create Queue First!")
        return

    if q.is_full():
        messagebox.showinfo("Queue", "Queue is Full")
    else:
        messagebox.showinfo("Queue", "Queue is Not Full")


def clear_queue():
    if q is None:
        return

    q.queue.clear()
    update_display()


def update_display():
    queue_box.delete(0, tk.END)

    if q is None:
        return

    for item in q.queue:
        queue_box.insert(tk.END, item)


# ---------------- Window ---------------- #

root = tk.Tk()
root.title("Queue GUI")
root.geometry("600x500")
root.configure(bg="#F4F4F4")

q = None

title = tk.Label(root,
                 text="QUEUE IMPLEMENTATION",
                 font=("Arial", 20, "bold"),
                 bg="#F4F4F4",
                 fg="darkblue")
title.pack(pady=10)

frame1 = tk.Frame(root, bg="#F4F4F4")
frame1.pack()

tk.Label(frame1,
         text="Queue Size:",
         font=("Arial", 12),
         bg="#F4F4F4").grid(row=0, column=0, padx=5)

size_entry = tk.Entry(frame1, width=10)
size_entry.grid(row=0, column=1)

tk.Button(frame1,
          text="Create Queue",
          command=create_queue,
          bg="green",
          fg="white").grid(row=0, column=2, padx=10)

frame2 = tk.Frame(root, bg="#F4F4F4")
frame2.pack(pady=20)

tk.Label(frame2,
         text="Item:",
         font=("Arial", 12),
         bg="#F4F4F4").grid(row=0, column=0)

item_entry = tk.Entry(frame2, width=20)
item_entry.grid(row=0, column=1)

tk.Button(frame2,
          text="Enqueue",
          command=enqueue_item,
          bg="#4CAF50",
          fg="white").grid(row=0, column=2, padx=5)

tk.Button(frame2,
          text="Dequeue",
          command=dequeue_item,
          bg="#F44336",
          fg="white").grid(row=0, column=3, padx=5)

frame3 = tk.Frame(root, bg="#F4F4F4")
frame3.pack()

tk.Button(frame3,
          text="Peek",
          command=peek_item,
          width=12).grid(row=0, column=0, padx=5)

tk.Button(frame3,
          text="Traverse",
          command=update_display,
          width=12).grid(row=0, column=1, padx=5)

tk.Button(frame3,
          text="Is Empty",
          command=check_empty,
          width=12).grid(row=0, column=2, padx=5)

tk.Button(frame3,
          text="Is Full",
          command=check_full,
          width=12).grid(row=0, column=3, padx=5)

tk.Button(frame3,
          text="Clear Queue",
          command=clear_queue,
          width=12,
          bg="orange").grid(row=0, column=4, padx=5)

tk.Label(root,
         text="Queue Elements",
         font=("Arial", 14, "bold"),
         bg="#F4F4F4").pack(pady=10)

queue_box = tk.Listbox(root,
                       width=40,
                       height=10,
                       font=("Arial", 12))
queue_box.pack()

root.mainloop()
