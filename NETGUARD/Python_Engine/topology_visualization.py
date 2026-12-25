
import matplotlib.pyplot as plt
import networkx as nx


def visualize_network_topology(graph, original_links):

    print("\n" + "=" * 45)
    print("     NETGUARD DYNAMIC TOPOLOGY VISUALIZATION")
    print("=" * 45)

    positions = {
        "Router0": (0, 3),
        "Router1": (4, 3),
        "Switch0": (0, 2),
        "Switch1": (4, 2),
        "Switch2": (-1, 1),
        "Switch3": (1, 1),
        "Switch4": (3, 1),
        "Switch5": (5, 1),
        "Server0": (1, 3),
        "PC0": (-1.5, 0),
        "PC1": (-0.5, 0),
        "PC2": (0.5, 0),
        "PC3": (1.5, 0),
        "PC4": (2.5, 0),
        "PC5": (3.5, 0),
        "PC6": (4.5, 0),
        "PC7": (5.5, 0)
    }

    plt.figure(figsize=(14, 8))

    active_edges = [
        (a, b) for a, b in original_links
        if graph.has_edge(a, b)
    ]

    failed_edges = [
        (a, b) for a, b in original_links
        if not graph.has_edge(a, b)
    ]

    # Draw active links
    nx.draw_networkx_edges(
        graph,
        positions,
        edgelist=active_edges,
        edge_color="green",
        width=2
    )

    # Draw failed links
    nx.draw_networkx_edges(
        graph,
        positions,
        edgelist=failed_edges,
        edge_color="red",
        width=3,
        style="dashed"
    )

    # Device colors
    colors = []

    for device in graph.nodes():

        device_type = graph.nodes[device]["device_type"]

        if device_type == "Router":
            colors.append("orange")
        elif device_type == "Core Switch":
            colors.append("skyblue")
        elif device_type == "Access Switch":
            colors.append("lightgreen")
        elif device_type == "Server":
            colors.append("salmon")
        else:
            colors.append("lightgray")

    nx.draw_networkx_nodes(
        graph,
        positions,
        node_color=colors,
        node_size=1800,
        edgecolors="black"
    )

    nx.draw_networkx_labels(
        graph,
        positions,
        font_size=9,
        font_weight="bold"
    )

    plt.title(
        "NETGUARD - Dynamic Network Topology",
        fontsize=16,
        fontweight="bold"
    )

    plt.figtext(
        0.5, 0.02,
        "GREEN = ACTIVE LINK       RED DASHED = FAILED LINK",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

    plt.axis("off")
    plt.tight_layout()

    plt.savefig(
        "NETGUARD_Topology.png",
        dpi=300,
        bbox_inches="tight"
    )

    print(f"\nActive Links : {len(active_edges)}")
    print(f"Failed Links : {len(failed_edges)}")

    print("\nTopology image saved as NETGUARD_Topology.png")

    plt.show()


if __name__ == "__main__":

    from topology import G, links

    visualize_network_topology(G, links)
