import tkinter as tk
from tkinter import messagebox
from collections import deque, defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2):
        if vertex1 in self.graph and vertex2 in self.graph:
            self.graph[vertex1].append(vertex2)
            self.graph[vertex2].append(vertex1)

    def bfs_tree(self, start):
        visited = set()
        bfs_tree = defaultdict(list)

        queue = deque([start])
        visited.add(start)

        while queue:
            current = queue.popleft()

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    bfs_tree[current].append(neighbor)
                    queue.append(neighbor)

        return bfs_tree


class BFS_GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("BFS Graph Traversal")
        self.root.geometry("1000x700")

        self.graph = Graph()

        # ---------------- TITLE ----------------
        title = tk.Label(
            root,
            text="Breadth-First Search (BFS)",
            font=("Arial", 22, "bold"),
            fg="darkblue"
        )
        title.pack(pady=10)

        # ---------------- INPUT FRAME ----------------
        input_frame = tk.Frame(root)
        input_frame.pack(pady=10)

        # Vertices
        tk.Label(
            input_frame,
            text="Vertices:",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=0, padx=5)

        self.vertex_entry = tk.Entry(
            input_frame,
            width=35,
            font=("Arial", 12)
        )
        self.vertex_entry.grid(row=0, column=1, padx=5)

        tk.Label(
            input_frame,
            text="Example: A B C D E F",
            fg="gray"
        ).grid(row=0, column=2)

        # Edges
        tk.Label(
            input_frame,
            text="Edges:",
            font=("Arial", 12, "bold")
        ).grid(row=1, column=0, padx=5, pady=10)

        self.edge_entry = tk.Entry(
            input_frame,
            width=35,
            font=("Arial", 12)
        )
        self.edge_entry.grid(row=1, column=1, padx=5)

        tk.Label(
            input_frame,
            text="Example: A-B A-C B-D B-E C-F",
            fg="gray"
        ).grid(row=1, column=2)

        # Starting vertex
        tk.Label(
            input_frame,
            text="Start Vertex:",
            font=("Arial", 12, "bold")
        ).grid(row=2, column=0, padx=5)

        self.start_entry = tk.Entry(
            input_frame,
            width=10,
            font=("Arial", 12)
        )
        self.start_entry.grid(row=2, column=1, sticky="w", padx=5)

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Create Graph",
            command=self.create_graph,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            button_frame,
            text="Run BFS",
            command=self.run_bfs,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_all,
            bg="#f44336",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15
        ).grid(row=0, column=2, padx=10)

        # ---------------- CANVAS ----------------
        tk.Label(
            root,
            text="Graph Visualization",
            font=("Arial", 14, "bold")
        ).pack()

        self.canvas = tk.Canvas(
            root,
            width=900,
            height=350,
            bg="white",
            highlightthickness=1,
            highlightbackground="gray"
        )
        self.canvas.pack(pady=10)

        # ---------------- OUTPUT ----------------
        tk.Label(
            root,
            text="BFS Output",
            font=("Arial", 14, "bold")
        ).pack()

        self.output = tk.Text(
            root,
            width=80,
            height=10,
            font=("Courier New", 11)
        )
        self.output.pack(pady=10)

    # ------------------------------------------------
    # CREATE GRAPH
    # ------------------------------------------------
    def create_graph(self):
        self.graph = Graph()

        vertices = self.vertex_entry.get().strip().split()

        if not vertices:
            messagebox.showerror(
                "Error",
                "Please enter vertices."
            )
            return

        # Add vertices
        for vertex in vertices:
            self.graph.add_vertex(vertex)

        # Add edges
        edges = self.edge_entry.get().strip().split()

        for edge in edges:
            if "-" not in edge:
                messagebox.showerror(
                    "Error",
                    f"Invalid edge: {edge}\nUse format A-B."
                )
                return

            v1, v2 = edge.split("-", 1)

            if v1 not in self.graph.graph or v2 not in self.graph.graph:
                messagebox.showerror(
                    "Error",
                    f"Vertex not found in edge: {edge}"
                )
                return

            self.graph.add_edge(v1, v2)

        self.draw_graph()

        self.output.delete("1.0", tk.END)
        self.output.insert(
            tk.END,
            "Graph created successfully!\n\n"
        )

        for vertex, edges in self.graph.graph.items():
            self.output.insert(
                tk.END,
                f"{vertex}: {edges}\n"
            )

    # ------------------------------------------------
    # RUN BFS
    # ------------------------------------------------
    def run_bfs(self):
        start = self.start_entry.get().strip()

        if not start:
            messagebox.showerror(
                "Error",
                "Please enter a starting vertex."
            )
            return

        if start not in self.graph.graph:
            messagebox.showerror(
                "Error",
                f"Vertex '{start}' does not exist."
            )
            return

        bfs_tree = self.graph.bfs_tree(start)

        self.output.delete("1.0", tk.END)

        self.output.insert(
            tk.END,
            f"Breadth-First Tree starting from {start}:\n"
        )
        self.output.insert(
            tk.END,
            "-" * 50 + "\n"
        )

        # BFS tree
        for vertex, children in bfs_tree.items():
            self.output.insert(
                tk.END,
                f"{vertex}: {children}\n"
            )

        # BFS traversal order
        traversal = []

        queue = deque([start])
        visited = {start}

        while queue:
            current = queue.popleft()
            traversal.append(current)

            for neighbor in self.graph.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        self.output.insert(
            tk.END,
            "\nBFS Traversal:\n"
        )
        self.output.insert(
            tk.END,
            " → ".join(traversal)
        )

        # Draw BFS tree
        self.draw_bfs_tree(bfs_tree, start)

    # ------------------------------------------------
    # DRAW GRAPH
    # ------------------------------------------------
    def draw_graph(self):
        self.canvas.delete("all")

        vertices = list(self.graph.graph.keys())

        if not vertices:
            return

        # Position vertices in a circle
        center_x = 450
        center_y = 175
        radius = 120

        positions = {}

        import math

        for i, vertex in enumerate(vertices):
            angle = 2 * math.pi * i / len(vertices)

            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)

            positions[vertex] = (x, y)

        # Draw edges first
        drawn_edges = set()

        for vertex in self.graph.graph:
            for neighbor in self.graph.graph[vertex]:

                edge = tuple(sorted([vertex, neighbor]))

                if edge in drawn_edges:
                    continue

                drawn_edges.add(edge)

                x1, y1 = positions[vertex]
                x2, y2 = positions[neighbor]

                self.canvas.create_line(
                    x1, y1,
                    x2, y2,
                    width=2,
                    fill="gray"
                )

        # Draw vertices
        for vertex, (x, y) in positions.items():

            self.canvas.create_oval(
                x - 25,
                y - 25,
                x + 25,
                y + 25,
                fill="lightblue",
                outline="darkblue",
                width=3
            )

            self.canvas.create_text(
                x,
                y,
                text=vertex,
                font=("Arial", 14, "bold")
            )

    # ------------------------------------------------
    # DRAW BFS TREE
    # ------------------------------------------------
    def draw_bfs_tree(self, bfs_tree, start):
        self.canvas.delete("all")

        # Get BFS order
        levels = defaultdict(list)

        queue = deque([(start, 0)])
        visited = {start}

        while queue:
            vertex, level = queue.popleft()

            levels[level].append(vertex)

            for child in bfs_tree[vertex]:
                if child not in visited:
                    visited.add(child)
                    queue.append((child, level + 1))

        positions = {}

        canvas_width = 900

        # Calculate positions level by level
        for level, vertices in levels.items():

            y = 70 + level * 100

            spacing = canvas_width / (len(vertices) + 1)

            for i, vertex in enumerate(vertices):
                x = spacing * (i + 1)

                positions[vertex] = (x, y)

        # Draw tree edges
        for parent in bfs_tree:

            for child in bfs_tree[parent]:

                x1, y1 = positions[parent]
                x2, y2 = positions[child]

                self.canvas.create_line(
                    x1,
                    y1,
                    x2,
                    y2,
                    fill="green",
                    width=3
                )

        # Draw nodes
        for vertex, (x, y) in positions.items():

            color = "orange" if vertex == start else "lightgreen"

            self.canvas.create_oval(
                x - 25,
                y - 25,
                x + 25,
                y + 25,
                fill=color,
                outline="black",
                width=2
            )

            self.canvas.create_text(
                x,
                y,
                text=vertex,
                font=("Arial", 14, "bold")
            )

    # ------------------------------------------------
    # CLEAR
    # ------------------------------------------------
    def clear_all(self):
        self.vertex_entry.delete(0, tk.END)
        self.edge_entry.delete(0, tk.END)
        self.start_entry.delete(0, tk.END)

        self.canvas.delete("all")
        self.output.delete("1.0", tk.END)

        self.graph = Graph()


# ----------------------------------------------------
# MAIN PROGRAM
# ----------------------------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = BFS_GUI(root)
    root.mainloop()
