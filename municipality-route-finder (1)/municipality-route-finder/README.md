# Municipality Route Finder: Graph Pathfinding Project

A console application that models part of a municipality as a graph. The user picks a starting point (Point A), a destination (Point B), and an algorithm (BFS or DFS). The program then prints a valid route if one exists.

## Municipality modeled
**Vigan City, Ilocos Sur, Philippines**, specifically a simplified model of its UNESCO-listed historic center. The graph has 20 locations: plazas (Plaza Salcedo, Plaza Burgos), Vigan Cathedral, museums and ancestral houses (Crisologo Museum, Syquia Mansion, Arce Mansion, Padre Burgos House, Burgos National Museum), government buildings (Provincial Capitol, City Hall), the public market, Pagburnayan Pottery, the Convention Center, and key streets and districts (Calle Crisologo, Mestizo District, Quirino Boulevard, Quezon Avenue, Burgos Street).

**Assumptions**
- This is a **simplified map**, not a survey-accurate one. Landmarks are real, but the connections between them are approximations based on general layout (for example, Plaza Salcedo is next to the cathedral, and the Mestizo District runs south from Plaza Burgos). It is not for real navigation.
- All roads and walkways are two-way (undirected edges).
- The graph is **unweighted**, so every connection counts as one step. That is why BFS and DFS are the suitable algorithms.
- "Bantay Bell Tower" and "Baluarte Zoo" lie outside the modeled historic center and are connected only to each other. This is intentional, to demonstrate the "no route" case.
- To change or refine the map, edit `data/graph.json` (a list of `nodes` and `edges`). No code changes are needed.

## How to run
Requires Python 3.8+ (no external libraries).

```bash
python main.py            # interactive mode
python main.py --demo     # runs sample searches
python -m unittest discover -s tests -t .   # run the tests
```

You can type a location name (not case-sensitive) or its number from the list.

## Project structure
```
main.py                     entry point
data/graph.json             the graph (nodes and edges)
route_finder/graph.py       Graph class + JSON loader
route_finder/algorithms.py  BFS, DFS, route validator (written from scratch)
route_finder/main.py        console interaction
tests/test_algorithms.py    automated tests
CONTRIBUTIONS.md            record of each member's work
```

## Graph representation
An **adjacency list**: a dictionary mapping each location to a list of directly connected locations. Each road is stored in both directions. This makes finding a location's neighbors fast and uses little memory for a sparse map like a town.

The map has 20 nodes and 27 edges, with several loops (for example Plaza Salcedo, Vigan Cathedral, Burgos Street, Plaza Burgos) so the algorithms have different routes to explore.

## Algorithms
**BFS (Breadth-First Search)** uses a **queue**. It visits the start, then all its neighbors, then their neighbors, and so on, level by level. A `parent` dictionary records how each location was reached (and doubles as the visited set). When the goal is found, the route is rebuilt by following parents backwards. Because it expands in order of distance, BFS **always finds a route with the fewest edges**.

**DFS (Depth-First Search)** uses a **stack**. It follows one path as far as it can before backtracking. It uses the same `parent` and visited idea. DFS **finds a valid route but not necessarily the shortest**. In the demo below, DFS takes 11 steps from Padre Burgos House to Syquia Mansion where BFS takes 3.

Both return `None` when the queue or stack empties without reaching the goal, meaning no route exists. Neighbors are sorted alphabetically so results are repeatable.

## Handling unsuccessful searches
- **Unknown location**: the program prints `Unknown location: '...'` and asks again.
- **Invalid algorithm choice**: it asks for 1 or 2 again.
- **No route**: it prints `No route found: there is no path from X to Y`.
- **Same start and destination**: returns a route containing just that location.

## Example output
```
Starting point: Plaza Salcedo
Destination: Calle Crisologo
Algorithm: BFS

Route found (BFS, 3 step(s)):
Plaza Salcedo -> Vigan Cathedral -> Crisologo Museum -> Calle Crisologo
------------------------------------------------------------
Starting point: Plaza Salcedo
Destination: Calle Crisologo
Algorithm: DFS

Route found (DFS, 5 step(s)):
Plaza Salcedo -> Burgos Street -> Burgos National Museum -> Padre Burgos House -> Mestizo District -> Calle Crisologo
------------------------------------------------------------
Starting point: Padre Burgos House
Destination: Syquia Mansion
Algorithm: BFS

Route found (BFS, 3 step(s)):
Padre Burgos House -> Mestizo District -> Quirino Boulevard -> Syquia Mansion
------------------------------------------------------------
Starting point: Padre Burgos House
Destination: Syquia Mansion
Algorithm: DFS

Route found (DFS, 11 step(s)):
Padre Burgos House -> Burgos National Museum -> Burgos Street -> Plaza Burgos -> Ilocos Sur Provincial Capitol -> Quezon Avenue -> Vigan City Hall -> Vigan Public Market -> Pagburnayan Pottery -> Vigan Convention Center -> Quirino Boulevard -> Syquia Mansion
------------------------------------------------------------
Starting point: Plaza Salcedo
Destination: Bantay Bell Tower
Algorithm: BFS

No route found: there is no path from Plaza Salcedo to Bantay Bell Tower (BFS).
------------------------------------------------------------
Starting point: Plaza Salcedo
Destination: Bantay Bell Tower
Algorithm: DFS

No route found: there is no path from Plaza Salcedo to Bantay Bell Tower (DFS).
------------------------------------------------------------
```

## How we tested
Automated tests in `tests/test_algorithms.py` (9 tests, all passing):
1. The graph has at least 15 locations.
2. BFS and DFS routes start and end at the right locations and are **valid** (every consecutive pair has an edge).
3. For **every pair of locations**, BFS length equals the true shortest distance, checked with an independent distance calculation.
4. For every reachable pair, DFS returns a valid route.
5. DFS is sometimes longer than BFS, confirming the two behave differently.
6. Disconnected areas (Plaza Salcedo to Bantay Bell Tower) return no route for both algorithms.
7. Same start and destination, and unknown or case-insensitive location lookup, are handled.

We also ran the interactive app manually with bad input (unknown names, invalid algorithm numbers) to check the error messages.

## Team contributions
See [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
