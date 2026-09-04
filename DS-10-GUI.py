import tkinter as tk
from tkinter import messagebox

SIZE = 10

hashTable = [-1] * SIZE

def hash_function(key):
    return key % SIZE

def insert():
    try:
        key = int(entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer.")
        return

    index = hash_function(key)

    if hashTable[index] == -1:
        hashTable[index] = key
        messagebox.showinfo(
            "Success",
            "Element " + str(key) + " inserted at index " + str(index)
        )
        entry.delete(0, tk.END)
        display()
    else:
        messagebox.showerror(
            "Collision",
            "Collision occurred at index " + str(index)
        )

def delete_element():
    try:
        key = int(entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer.")
        return

    index = hash_function(key)

    if hashTable[index] == key:
        hashTable[index] = -1
        messagebox.showinfo(
            "Success",
            "Element " + str(key) + " deleted successfully."
        )
        entry.delete(0, tk.END)
        display()
    else:
        messagebox.showerror(
            "Not Found",
            "Element " + str(key) + " not found."
        )

def display():
    for widget in table_frame.winfo_children():
        widget.destroy()

    tk.Label(
        table_frame,
        text="Index",
        font=("Arial", 11, "bold"),
        bg="#34495e",
        fg="white",
        width=10
    ).grid(row=0, column=0, padx=2, pady=2)

    tk.Label(
        table_frame,
        text="Value",
        font=("Arial", 11, "bold"),
        bg="#34495e",
        fg="white",
        width=15
    ).grid(row=0, column=1, padx=2, pady=2)

    for i in range(SIZE):

        if hashTable[i] == -1:
            value = "Empty"
            color = "#ecf0f1"
        else:
            value = str(hashTable[i])
            color = "#2ecc71"

        tk.Label(
            table_frame,
            text=str(i),
            font=("Arial", 11),
            bg="#bdc3c7",
            width=10
        ).grid(row=i + 1, column=0, padx=2, pady=2)

        tk.Label(
            table_frame,
            text=value,
            font=("Arial", 11, "bold"),
            bg=color,
            width=15
        ).grid(row=i + 1, column=1, padx=2, pady=2)

def clear_table():
    global hashTable

    hashTable = [-1] * SIZE
    entry.delete(0, tk.END)
    display()

    messagebox.showinfo("Clear", "Hash table cleared.")

def exit_program():
    root.destroy()

root = tk.Tk()
root.title("Hash Table - Insert, Delete and Traversal")
root.geometry("500x650")
root.configure(bg="#f5f6fa")
root.resizable(False, False)

title = tk.Label(
    root,
    text="HASH TABLE",
    font=("Arial", 24, "bold"),
    bg="#2c3e50",
    fg="white",
    pady=15
)

title.pack(fill="x")

input_frame = tk.Frame(
    root,
    bg="#f5f6fa"
)

input_frame.pack(pady=20)

tk.Label(
    input_frame,
    text="Enter Key:",
    font=("Arial", 12, "bold"),
    bg="#f5f6fa"
).grid(row=0, column=0, padx=5)

entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=15
)

entry.grid(row=0, column=1, padx=5)

button_frame = tk.Frame(
    root,
    bg="#f5f6fa"
)

button_frame.pack(pady=10)

insert_button = tk.Button(
    button_frame,
    text="Insert",
    command=insert,
    bg="#27ae60",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12
)

insert_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(
    button_frame,
    text="Delete",
    command=delete_element,
    bg="#e74c3c",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12
)

delete_button.grid(row=0, column=1, padx=5)

display_button = tk.Button(
    button_frame,
    text="Traverse",
    command=display,
    bg="#3498db",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12
)

display_button.grid(row=0, column=2, padx=5)

clear_button = tk.Button(
    root,
    text="Clear Table",
    command=clear_table,
    bg="#f39c12",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
)

clear_button.pack(pady=10)

tk.Label(
    root,
    text="Hash Table",
    font=("Arial", 16, "bold"),
    bg="#f5f6fa",
    fg="#2c3e50"
).pack(pady=10)

table_frame = tk.Frame(
    root,
    bg="#f5f6fa"
)

table_frame.pack()

exit_button = tk.Button(
    root,
    text="Exit",
    command=exit_program,
    bg="#2c3e50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
)

exit_button.pack(pady=20)

display()

root.mainloop()
