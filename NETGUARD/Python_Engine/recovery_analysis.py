
import networkx as nx
from topology import links
from event_logger import log_network_event


def analyze_link_recovery(graph, device_a, device_b):

    print("\n" + "=" * 45)
    print("       NETGUARD NETWORK RECOVERY ANALYSIS")
    print("=" * 45)

    print(f"\nRestored Link: {device_a} <--> {device_b}")

    # Validate devices
    if device_a not in graph or device_b not in graph:
        print("\nERROR: Invalid device name.")
        return

    # Validate original physical link
    if (
        (device_a, device_b) not in links
        and (device_b, device_a) not in links
    ):
        print("\nERROR: This link does not exist in the original topology.")
        print("Recovery operation rejected.")
        return

    # Check current link state
    if graph.has_edge(device_a, device_b):
        print("\nLink is already active.")
        return

    # Restore the failed link
    graph.add_edge(device_a, device_b)

    # Analyze restored network
    reachable = nx.node_connected_component(
        graph, "Server0"
    )

    impacted = set(graph.nodes()) - reachable

    print("\nRecovery Analysis:")

    print(f"Reachable from Server0 : {len(reachable)}")
    print(f"Impacted Devices       : {len(impacted)}")

    if impacted:

        print("\nStill Impacted Devices:")

        for device in sorted(impacted):
            print(f" - {device}")

    else:

        print("\nAll devices are reachable from Server0.")

    # Log recovery event
    log_network_event(
        "SIMULATED LINK RECOVERY",
        device_a,
        device_b,
        len(reachable),
        impacted
    )

    print("\nLink restored successfully.")
    print("Recovery analysis completed.")


if __name__ == "__main__":

    from topology import G

    analyze_link_recovery(G, "Switch0", "Switch2")