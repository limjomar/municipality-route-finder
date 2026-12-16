"""Console UI for the Municipality Route Finder."""
import argparse
import os

from .algorithms import bfs, dfs
from .graph import load_graph

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "..", "data", "graph.json")
ALGORITHMS = {"1": ("BFS", bfs), "2": ("DFS", dfs)}


def show_locations(graph):
    print("\nAvailable locations:")
    for i, name in enumerate(graph.nodes, 1):
        print(f"  {i:2}. {name}")


def ask_location(graph, prompt):
    """Accepts a name or a list number. Re-asks until a known location is given."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and 1 <= int(text) <= len(graph.nodes):
            return graph.nodes[int(text) - 1]
        found = graph.find_location(text)
        if found:
            return found
        print(f"  Unknown location: '{text}'. Please choose from the list above.")


def ask_algorithm():
    print("Choose an algorithm:")
    print("  1. BFS (fewest connections)")
    print("  2. DFS (any valid route)")
    while True:
        choice = input("> ").strip()
        if choice in ALGORITHMS:
            return ALGORITHMS[choice]
        print("  Please enter 1 or 2.")


def print_result(route, start, goal, algo_name):
    print()
    if route is None:
        print(f"No route found: there is no path from {start} to {goal} ({algo_name}).")
    else:
        print(f"Route found ({algo_name}, {len(route) - 1} step(s)):")
        print(" -> ".join(route))


def interactive(graph, municipality):
    print(f"=== Municipality Route Finder: {municipality} ===")
    while True:
        show_locations(graph)
        start = ask_location(graph, "\nStarting point: ")
        goal = ask_location(graph, "Destination: ")
        name, func = ask_algorithm()
        print_result(func(graph, start, goal), start, goal, name)
        again = input("\nFind another route? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


def demo(graph):
    cases = [
        ("Plaza Salcedo", "Calle Crisologo", "BFS", bfs),
        ("Plaza Salcedo", "Calle Crisologo", "DFS", dfs),
        ("Padre Burgos House", "Syquia Mansion", "BFS", bfs),
        ("Padre Burgos House", "Syquia Mansion", "DFS", dfs),
        ("Plaza Salcedo", "Bantay Bell Tower", "BFS", bfs),
        ("Plaza Salcedo", "Bantay Bell Tower", "DFS", dfs),
    ]
    for start, goal, name, func in cases:
        print(f"Starting point: {start}\nDestination: {goal}\nAlgorithm: {name}")
        print_result(func(graph, start, goal), start, goal, name)
        print("-" * 60)


def main():
    parser = argparse.ArgumentParser(description="Municipality Route Finder")
    parser.add_argument("--data", default=DEFAULT_DATA, help="path to graph JSON file")
    parser.add_argument("--demo", action="store_true", help="run sample searches")
    args = parser.parse_args()
    graph, municipality = load_graph(args.data)
    if args.demo:
        demo(graph)
    else:
        interactive(graph, municipality)


if __name__ == "__main__":
    main()
