
import json

from algorithms.dijkstra import build_graph
from algorithms.tsp import nearest_neighbor

with open("data/locations.json", "r") as file:
    location_data = json.load(file)

graph = build_graph(location_data)

destinations = ["def", "ghi", "jkl", "mnop", "qrst"]

route, total_distance = nearest_neighbor(
    graph,
    "abc",
    destinations
)

print("\nCOURIER DELIVERY ROUTE")
print("-" * 40)

print(" -> ".join(route))

print("Total Route Distance:", total_distance, "km")
