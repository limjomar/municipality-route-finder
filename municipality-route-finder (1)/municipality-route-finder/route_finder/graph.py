"""Graph representation: an undirected graph stored as an adjacency list."""
import json


class Graph:
    def __init__(self):
        self.adjacency = {}  

    def add_node(self, name):
        self.adjacency.setdefault(name, [])

    def add_edge(self, a, b):
        """Roads are two-way, so the edge is stored in both directions."""
        self.add_node(a)
        self.add_node(b)
        if b not in self.adjacency[a]:
            self.adjacency[a].append(b)
        if a not in self.adjacency[b]:
            self.adjacency[b].append(a)

    def has_edge(self, a, b):
        return b in self.adjacency.get(a, [])

    def neighbors(self, name):
        return sorted(self.adjacency[name])

    @property
    def nodes(self):
        return sorted(self.adjacency)

    def find_location(self, text):
        """Match user text to a location (case-insensitive). Returns name or None."""
        wanted = text.strip().lower()
        for name in self.adjacency:
            if name.lower() == wanted:
                return name
        return None


def load_graph(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    g = Graph()
    for node in data["nodes"]:
        g.add_node(node)
    for a, b in data["edges"]:
        g.add_edge(a, b)
    return g, data.get("municipality", "Unknown municipality")
