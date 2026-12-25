import networkx as nx
from topology import G


def assess_network_risk(graph):

    print("\n" + "=" * 45)
    print("       NETGUARD NETWORK RISK ASSESSMENT")
    print("=" * 45)

    total_links = graph.number_of_edges()
    total_devices = graph.number_of_nodes()

    bridges = list(nx.bridges(graph))
    critical_devices = list(nx.articulation_points(graph))

    bridge_percentage = (
        len(bridges) / total_links * 100
        if total_links > 0 else 0
    )

    print(f"\nTotal Devices       : {total_devices}")
    print(f"Total Links         : {total_links}")
    print(f"Critical Links      : {len(bridges)}")
    print(f"Critical Devices    : {len(critical_devices)}")
    print(f"Critical Link Ratio : {bridge_percentage:.2f}%")

    # Topology-based risk classification
    if bridge_percentage >= 75:
        risk_level = "HIGH"
    elif bridge_percentage >= 40:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    print(f"\nNETWORK RISK LEVEL: {risk_level}")

    print("\nCritical Links:")
    for link in bridges:
        print(f" - {link[0]} <--> {link[1]}")

    print("\nCritical Devices:")
    for device in sorted(critical_devices):
        print(f" - {device}")

    print("\nRecommendations:")

    if bridges:
        print("- Add redundant links where technically appropriate.")

    if critical_devices:
        print("- Review critical devices for redundancy.")

    if not bridges and not critical_devices:
        print("- No single-link or single-device cut points detected.")

    print("\nRisk assessment completed.")


if __name__ == "__main__":
    assess_network_risk(G)