
import networkx as nx
from event_logger import log_network_event


def analyze_link_failure(graph, device_a, device_b):

    print("\n" + "=" * 45)
    print("       NETGUARD FAILURE IMPACT ANALYSIS")
    print("=" * 45)

    # Input validation
    device_a = str(device_a).strip()
    device_b = str(device_b).strip()

    if not device_a or not device_b:
        print("\nERROR: Device names cannot be empty.")
        return

    if device_a == device_b:
        print("\nERROR: Both devices cannot be the same.")
        return

    if device_a not in graph or device_b not in graph:
        print("\nERROR: Invalid device name.")
        return

    if not graph.has_edge(device_a, device_b):
        print("\nERROR: Link does not exist or is already down.")
        return

    if "Server0" not in graph:
        print("\nERROR: Server0 is missing from the network.")
        return

    print(f"\nFailed Link: {device_a} <--> {device_b}")

    # Simulate link failure
    graph.remove_edge(device_a, device_b)

    # Analyze network reachability
    reachable = nx.node_connected_component(graph, "Server0")
    impacted = set(graph.nodes()) - reachable

    print("\nFailure Analysis:")
    print(f"Reachable from Server0 : {len(reachable)}")
    print(f"Impacted Devices       : {len(impacted)}")

    if impacted:
        print("\nImpacted Devices:")
        for device in sorted(impacted):
            print(f" - {device}")
    else:
        print("\nNo devices disconnected from Server0.")

    # Save event
    log_network_event(
        "SIMULATED LINK FAILURE",
        device_a,
        device_b,
        len(reachable),
        impacted
    )

    print("\nLink failure simulated successfully.")
    print("Analysis completed.")


if __name__ == "__main__":
    from topology import G
    analyze_link_failure(G, "Switch0", "Switch2")
