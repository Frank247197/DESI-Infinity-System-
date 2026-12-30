"""Core data structures for scientific and computational workloads."""

from collections import deque


class BoundedQueue:
    def __init__(self, capacity=1000):
        if capacity < 1:
            raise ValueError("Capacity must be positive.")

        self.capacity = capacity
        self.items = deque()

    def enqueue(self, item):
        if len(self.items) >= self.capacity:
            raise OverflowError("Queue capacity reached.")

        self.items.append(item)

    def dequeue(self):
        if not self.items:
            raise IndexError("Queue is empty.")

        return self.items.popleft()

    def __len__(self):
        return len(self.items)


class MinPriorityQueue:
    def __init__(self):
        self.items = []

    def push(self, priority, value):
        self.items.append((priority, value))
        self.items.sort(key=lambda item: item[0])

    def pop(self):
        if not self.items:
            raise IndexError("Priority queue is empty.")

        return self.items.pop(0)

    def __len__(self):
        return len(self.items)


class DisjointSet:
    def __init__(self, items=()):
        self.parent = {item: item for item in items}
        self.rank = {item: 0 for item in items}

    def add(self, item):
        if item not in self.parent:
            self.parent[item] = item
            self.rank[item] = 0

    def find(self, item):
        if item not in self.parent:
            raise KeyError(item)

        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])

        return self.parent[item]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a

        self.parent[root_b] = root_a

        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1

        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


class Graph:
    def __init__(self):
        self.adjacency = {}

    def add_vertex(self, vertex):
        self.adjacency.setdefault(vertex, set())

    def add_edge(self, source, destination, directed=False):
        self.add_vertex(source)
        self.add_vertex(destination)
        self.adjacency[source].add(destination)

        if not directed:
            self.adjacency[destination].add(source)

    def neighbors(self, vertex):
        return sorted(self.adjacency.get(vertex, set()), key=str)

    def breadth_first_search(self, start):
        if start not in self.adjacency:
            raise KeyError(start)

        visited = {start}
        queue = deque([start])
        result = []

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbor in self.neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return result

    def health_check(self):
        self.add_edge("A", "B")
        return "B" in self.neighbors("A")
