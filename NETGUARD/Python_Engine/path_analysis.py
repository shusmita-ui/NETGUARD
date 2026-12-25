import networkx as nx
from topology import G


def analyze_alternate_path(graph, source, destination, failed_link):

    print("\n" + "=" * 45)
    print("       NETGUARD ALTERNATE PATH ANALYSIS")
    print("=" * 45)

    print(f"\nSource      : {source}")
    print(f"Destination : {destination}")
    print(f"Failed Link : {failed_link[0]} <--> {failed_link[1]}")

    # Validate devices
    if source not in graph or destination not in graph:
        print("\nERROR: Source or destination does not exist.")
        return

    # Validate failed link
    if not graph.has_edge(*failed_link):
        print("\nERROR: Failed link does not exist.")
        return

    # Simulate failure
    test_graph = graph.copy()
    test_graph.remove_edge(*failed_link)

    # Check alternate path
    if nx.has_path(test_graph, source, destination):

        path = nx.shortest_path(test_graph, source, destination)

        print("\nALTERNATE PATH FOUND!")
        print(" -> ".join(path))
        print(f"Path Length: {len(path) - 1} links")

    else:

        print("\nNO ALTERNATE PATH AVAILABLE.")
        print("Source and destination are disconnected.")

    print("\nPath analysis completed.")


if __name__ == "__main__":
    analyze_alternate_path(
        G,
        "PC0",
        "Server0",
        ("Switch0", "Switch2")
    )