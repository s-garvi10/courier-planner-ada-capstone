
import json
import time

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra, get_path
from algorithms.tsp import nearest_neighbor


def load_data():

    with open("data/parcels.json", "r") as file:
        parcels = json.load(file)

    with open("data/locations.json", "r") as file:
        locations = json.load(file)

    return parcels, locations


def main():

    print("=" * 55)
    print("              MINI-COURIER PLANNER")
    print("=" * 55)

    parcels, location_data = load_data()

    # STEP 1: Sort parcels
    print("\n1. PARCEL PRIORITIZATION")

    start = time.perf_counter()

    sorted_parcels = merge_sort(parcels)

    sorting_time = time.perf_counter() - start

    for parcel in sorted_parcels:
        print(
            parcel["id"],
            "| Priority:", parcel["priority"],
            "| Deadline:", parcel["deadline"]
        )

    # STEP 2: Knapsack optimization
    print("\n2. OPTIMAL PACKAGE SELECTION")

    capacity = 10

    start = time.perf_counter()

    selected, total_value, dp = knapsack(
        sorted_parcels,
        capacity
    )

    knapsack_time = time.perf_counter() - start

    total_weight = sum(p["weight"] for p in selected)

    for parcel in selected:
        print(
            parcel["id"],
            "| Weight:", parcel["weight"],
            "| Value:", parcel["value"]
        )

    print("Total Weight:", total_weight, "kg")
    print("Total Value:", total_value)

    # STEP 3: Build graph
    print("\n3. DELIVERY GRAPH")

    graph = build_graph(location_data)

    print("Locations:", list(graph.keys()))
    print("Graph created successfully.")

    # STEP 4: Dijkstra shortest paths
    print("\n4. DIJKSTRA SHORTEST PATHS")

    start_time = time.perf_counter()

    distances, previous = dijkstra(graph, "W")

    dijkstra_time = time.perf_counter() - start_time

    for location in graph:
        path = get_path(previous, location)

        print(
            "W ->", location,
            "| Path:", " -> ".join(path),
            "| Distance:", distances[location], "km"
        )

    # STEP 5: TSP delivery route
    print("\n5. OPTIMIZED DELIVERY ROUTE")

    destinations = list(
        dict.fromkeys(p["destination"] for p in selected)
    )

    start_time = time.perf_counter()

    route, route_distance = nearest_neighbor(
        graph,
        "W",
        destinations
    )

    tsp_time = time.perf_counter() - start_time

    print("Route:", " -> ".join(route))
    print("Total Distance:", route_distance, "km")

    # STEP 6: Performance results
    print("\n6. PERFORMANCE ANALYSIS")
    print("-" * 45)

    print(f"Merge Sort: {sorting_time:.8f} seconds")
    print(f"Knapsack:   {knapsack_time:.8f} seconds")
    print(f"Dijkstra:   {dijkstra_time:.8f} seconds")
    print(f"TSP:        {tsp_time:.8f} seconds")

    print("\n" + "=" * 55)
    print("       COURIER PLANNING COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()
