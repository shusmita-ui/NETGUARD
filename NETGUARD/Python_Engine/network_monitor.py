
import networkx as nx


def monitor_network_state(graph, original_links):

    print("\n" + "=" * 50)
    print("       NETGUARD NETWORK HEALTH MONITOR")
    print("=" * 50)

    total_devices = graph.number_of_nodes()
    total_links = len(original_links)

    active_count = 0
    failed_count = 0

    print("\nLINK STATUS:")

    for device_a, device_b in original_links:

        if graph.has_edge(device_a, device_b):
            status = "ACTIVE"
            active_count += 1
        else:
            status = "FAILED"
            failed_count += 1

        print(
            f"{device_a:<10} <--> {device_b:<10} : {status}"
        )

    # Network connectivity analysis
    if nx.is_connected(graph):
        connectivity = "CONNECTED"
    else:
        connectivity = "DISCONNECTED"

    # Calculate network health
    if failed_count == 0 and connectivity == "CONNECTED":
        health = "HEALTHY"

    elif failed_count <= 2 and connectivity == "CONNECTED":
        health = "WARNING"

    else:
        health = "CRITICAL"

    # Network Health Summary
    print("\n" + "=" * 50)
    print("             NETWORK HEALTH SUMMARY")
    print("=" * 50)

    print(f"Total Devices       : {total_devices}")
    print(f"Total Links         : {total_links}")
    print(f"Active Links        : {active_count}")
    print(f"Failed Links        : {failed_count}")
    print(f"Network Connectivity: {connectivity}")
    print(f"Overall Health      : {health}")

    print("\n" + "=" * 50)
    print("Network monitoring completed.")
    print("=" * 50)


if __name__ == "__main__":

    from topology import G, links

    monitor_network_state(G, links)
