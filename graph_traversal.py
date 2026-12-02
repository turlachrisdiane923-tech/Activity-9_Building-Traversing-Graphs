from collections import deque


class Graph:
    """An undirected graph stored as a list of neighbor lists."""

    def __init__(self, vertex_count):
        if vertex_count < 0:
            raise ValueError("The number of vertices cannot be negative.")

        self.__V = vertex_count
        self.__adj = []

        # Make a separate neighbor list for every vertex.
        for _ in range(vertex_count):
            self.__adj.append([])

    def addEdge(self, u, v):
        """Connect u and v in both directions."""
        self._check_vertex(u)
        self._check_vertex(v)

        self.__adj[u].append(v)
        self.__adj[v].append(u)
        # For a directed graph, remove the line above that adds u to v.

    def neighbors(self, u):
        """Return the neighbors of vertex u."""
        self._check_vertex(u)
        return self.__adj[u]

    def _check_vertex(self, u):
        if not isinstance(u, int) or u < 0 or u >= self.__V:
            raise ValueError(f"Vertex must be an integer from 0 to {self.__V - 1}.")

    def print_adjacency_list(self):
        print("Adjacency List:")
        for vertex in range(self.__V):
            print(f"{vertex}: {self.__adj[vertex]}")

    # PART 3: Recursive DFS
    def dfsFrom(self, start):
        self._check_vertex(start)
        visited = [False] * self.__V
        order = []

        def visit(u):
            visited[u] = True
            order.append(u)
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    visit(v)

        visit(start)
        print()
        return order

    # PART 4: Iterative DFS using a stack
    def iterativeDFS(self, start):
        self._check_vertex(start)
        visited = [False] * self.__V
        stack = [start]
        order = []

        while stack:
            u = stack.pop()

            if visited[u]:
                continue

            visited[u] = True
            order.append(u)
            print(u, end=" ")

            # Reverse the list so the smallest neighbor is popped first.
            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)

        print()
        return order

    # PART 5: BFS using a queue; also records distance and parent.
    def bfs(self, start):
        self._check_vertex(start)
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V
        queue = deque()

        visited[start] = True
        distance[start] = 0
        queue.append(start)
        order = []

        while queue:
            u = queue.popleft()
            order.append(u)
            print(u, end=" ")

            for v in self.neighbors(u):
                if not visited[v]:
                    # Mark visited when adding it to the queue.
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print()
        return order, distance, parent

    # Counts separate groups of connected vertices.
    def countConnectedComponents(self):
        visited = [False] * self.__V
        count = 0

        for start in range(self.__V):
            if not visited[start]:
                count += 1
                stack = [start]
                visited[start] = True

                while stack:
                    u = stack.pop()
                    for v in self.neighbors(u):
                        if not visited[v]:
                            visited[v] = True
                            stack.append(v)

        return count

    # A graph is bipartite if its vertices can be split into two groups
    # so that no edge connects two vertices in the same group.
    def isBipartite(self):
        color = [-1] * self.__V

        for start in range(self.__V):
            if color[start] == -1:
                color[start] = 0
                queue = deque([start])

                while queue:
                    u = queue.popleft()

                    for v in self.neighbors(u):
                        if color[v] == -1:
                            color[v] = 1 - color[u]
                            queue.append(v)
                        elif color[v] == color[u]:
                            return False

        return True


def main():
    # The PDF refers to a target graph in Part 1, but that graph
    # is not shown in the uploaded copy. These are sample edges.
    graph = Graph(7)

    edges = [
        (0, 1),
        (0, 2),
        (1, 3),
        (1, 4),
        (2, 4),
        (3, 5),
        (4, 5)
    ]

    for u, v in edges:
        graph.addEdge(u, v)

    graph.print_adjacency_list()

    print("\nRecursive DFS starting at 0:")
    graph.dfsFrom(0)

    print("\nIterative DFS starting at 0 (neighbors pushed in reverse order):")
    graph.iterativeDFS(0)

    print("\nBFS starting at 0:")
    bfs_order, distance, parent = graph.bfs(0)
    print("BFS Order:", bfs_order)
    print("Distances:", distance)
    print("Parents:", parent)

    print("\nConnected Components:", graph.countConnectedComponents())
    print("Is Bipartite?:", graph.isBipartite())


if __name__ == "__main__":
    main()
