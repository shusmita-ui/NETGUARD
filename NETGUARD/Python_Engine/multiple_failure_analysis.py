
import networkx as nx


def analyze_multiple_failures(graph, failed_links):

    print("\n" + "=" * 45)
    print("     NETGUARD MULTIPLE FAILURE ANALYSIS")
    print("=" * 45)

    valid_failures = []
    seen_links = set()

    # Validate and apply failures
    for device_a, device_b in failed_links:

        device_a = str(device_a).strip()
        device_b = str(device_b).strip()

        if not device_a or not device_b:
            print("\nERROR: Device names cannot be empty.")
            continue

        if device_a == device_b:
            print("\nERROR: Both devices cannot be the same.")
            continue

        if device_a not in graph or device_b not in graph:
            print(f"\nERROR: Invalid devices: {device_a}, {device_b}")
            continue

        # Normalize link for duplicate detection
        link_key = frozenset([device_a, device_b])

        if link_key in seen_links:
            print(f"\nERROR: Duplicate link: {device_a} <--> {device_b}")
            continue

        seen_links.add(link_key)

        if not graph.has_edge(device_a, device_b):
            print(f"\nERROR: Link unavailable: {device_a} <--> {device_b}")
            continue

        valid_failures.append((device_a, device_b))

    if not valid_failures:
        print("\nNo valid link failures to simulate.")
        return

    if "Server0" not in graph:
        print("\nERROR: Server0 is missing from the network.")
        return

    # Apply validated failures
    for device_a, device_b in valid_failures:
        graph.remove_edge(device_a, device_b)

    print("\nSIMULATED FAILED LINKS:")

    for device_a, device_b in valid_failures:
        print(f" - {device_a} <--> {device_b}")

    # Analyze reachability
    reachable = nx.node_connected_component(graph, "Server0")
    impacted = set(graph.nodes()) - reachable

    print("\nMULTIPLE FAILURE IMPACT:")
    print(f"Total Devices          : {graph.number_of_nodes()}")
    print(f"Failed Links           : {len(valid_failures)}")
    print(f"Reachable Devices      : {len(reachable)}")
    print(f"Impacted Devices       : {len(impacted)}")

    if impacted:
        print("\nImpacted Devices:")
        for device in sorted(impacted):
            print(f" - {device}")
    else:
        print("\nNo devices disconnected from Server0.")

    if nx.is_connected(graph):
        print("\nNETWORK STATUS: CONNECTED")
    else:
        print("\nNETWORK STATUS: DISCONNECTED")

    print("\nMultiple failure analysis completed.")
