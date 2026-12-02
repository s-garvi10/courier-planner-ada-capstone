
import json

from algorithms.dijkstra import build_graph, dijkstra, get_path

with open("data/locations.json", "r") as file:
    location_data = json.load(file)

graph = build_graph(location_data)

distances, previous = dijkstra(graph, "abc")

print("\nDIJKSTRA SHORTEST PATHS")
print("-" * 40)

for location in graph:

    path = get_path(previous, location)

    print(
        "Warehouse to", location,
        "| Path:", " -> ".join(path),
        "| Distance:", distances[location], "km"
    )
