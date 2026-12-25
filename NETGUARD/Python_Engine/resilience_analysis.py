
import networkx as nx
from topology import G

def analyze_network_resilience(graph):

    print("\n" + "=" * 45)
    print("       NETGUARD NETWORK RESILIENCE")
    print("=" * 45)

    # Detect critical links (bridges)
    bridges = list(nx.bridges(graph))

    print(f"\nTotal Critical Links: {len(bridges)}")

    print("\nCritical Links:")
    for link in bridges:
        print(f"  {link[0]} <--> {link[1]}")

    # Detect critical devices (articulation points)
    articulation_points = list(nx.articulation_points(graph))

    print(f"\nCritical Devices: {len(articulation_points)}")

    print("\nCritical Devices List:")
    for device in sorted(articulation_points):
        print(f"  {device}")

    print("\nNetwork Resilience Analysis Completed.")


if __name__ == "__main__":
    analyze_network_resilience(G)
