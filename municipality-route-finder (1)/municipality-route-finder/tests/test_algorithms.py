import os
import unittest
from collections import deque

from route_finder.algorithms import bfs, dfs, is_valid_route
from route_finder.graph import load_graph

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "graph.json")


def shortest_edges(graph, a, b):
    """Independent distance check used to verify BFS optimality."""
    dist, q = {a: 0}, deque([a])
    while q:
        cur = q.popleft()
        for n in graph.neighbors(cur):
            if n not in dist:
                dist[n] = dist[cur] + 1
                q.append(n)
    return dist.get(b)


class RouteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g, _ = load_graph(DATA)

    def test_graph_has_at_least_15_nodes(self):
        self.assertGreaterEqual(len(self.g.nodes), 15)

    def test_bfs_valid_and_endpoints(self):
        r = bfs(self.g, "Plaza Salcedo", "Calle Crisologo")
        self.assertEqual((r[0], r[-1]), ("Plaza Salcedo", "Calle Crisologo"))
        self.assertTrue(is_valid_route(self.g, r))

    def test_dfs_valid_and_endpoints(self):
        r = dfs(self.g, "Plaza Salcedo", "Calle Crisologo")
        self.assertEqual((r[0], r[-1]), ("Plaza Salcedo", "Calle Crisologo"))
        self.assertTrue(is_valid_route(self.g, r))

    def test_bfs_is_shortest_for_every_pair(self):
        for a in self.g.nodes:
            for b in self.g.nodes:
                r = bfs(self.g, a, b)
                expected = shortest_edges(self.g, a, b)
                if expected is None:
                    self.assertIsNone(r)
                else:
                    self.assertEqual(len(r) - 1, expected)

    def test_dfs_valid_for_every_reachable_pair(self):
        for a in self.g.nodes:
            for b in self.g.nodes:
                r = dfs(self.g, a, b)
                if shortest_edges(self.g, a, b) is None:
                    self.assertIsNone(r)
                else:
                    self.assertTrue(is_valid_route(self.g, r))
                    self.assertEqual((r[0], r[-1]), (a, b))

    def test_dfs_not_always_shortest(self):
        # Shows why BFS and DFS differ on this map.
        longer = [(a, b) for a in self.g.nodes for b in self.g.nodes
                  if bfs(self.g, a, b) and len(dfs(self.g, a, b)) > len(bfs(self.g, a, b))]
        self.assertTrue(longer)

    def test_no_route_between_disconnected_areas(self):
        self.assertIsNone(bfs(self.g, "Plaza Salcedo", "Bantay Bell Tower"))
        self.assertIsNone(dfs(self.g, "Plaza Salcedo", "Bantay Bell Tower"))

    def test_same_start_and_goal(self):
        self.assertEqual(bfs(self.g, "Vigan Public Market", "Vigan Public Market"), ["Vigan Public Market"])
        self.assertEqual(dfs(self.g, "Vigan Public Market", "Vigan Public Market"), ["Vigan Public Market"])

    def test_unknown_location_lookup(self):
        self.assertIsNone(self.g.find_location("Atlantis"))
        self.assertEqual(self.g.find_location("  plaza salcedo "), "Plaza Salcedo")


if __name__ == "__main__":
    unittest.main()
