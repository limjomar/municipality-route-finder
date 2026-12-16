"""BFS and DFS written from scratch (no pathfinding libraries).

Both return a list of locations from start to goal, or None if no route exists.
"""
from collections import deque


def bfs(graph, start, goal):
    """Breadth-First Search: explores level by level using a queue.
    Finds a route with the FEWEST edges."""
    if start == goal:
        return [start]
    queue = deque([start])
    parent = {start: None}          
    while queue:
        current = queue.popleft()
        for nxt in graph.neighbors(current):
            if nxt in parent:
                continue
            parent[nxt] = current
            if nxt == goal:
                return _rebuild(parent, goal)
            queue.append(nxt)
    return None


def dfs(graph, start, goal):
    """Depth-First Search: goes as deep as possible using a stack.
    Finds a VALID route, but not necessarily the shortest."""
    if start == goal:
        return [start]
    stack = [start]
    parent = {start: None}
    while stack:
        current = stack.pop()
        if current == goal:
            return _rebuild(parent, goal)
        for nxt in reversed(graph.neighbors(current)):
            if nxt not in parent:
                parent[nxt] = current
                stack.append(nxt)
    return None


def _rebuild(parent, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def is_valid_route(graph, route):
    """A route is valid only if every consecutive pair has an edge."""
    return all(graph.has_edge(a, b) for a, b in zip(route, route[1:]))
