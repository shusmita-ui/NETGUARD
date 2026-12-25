
import networkx as nx


def compare_failure_scenarios(graph, scenarios):

    print("\n" + "=" * 50)
    print("      NETGUARD FAILURE SCENARIO COMPARISON")
    print("=" * 50)

    results = []

    for scenario_name, failed_links in scenarios:

        test_graph = graph.copy()
        valid_failures = 0

        for device_a, device_b in failed_links:

            if test_graph.has_edge(device_a, device_b):
                test_graph.remove_edge(device_a, device_b)
                valid_failures += 1

        if valid_failures == 0:
            print(f"\n{scenario_name}: No valid failures.")
            continue

        reachable = nx.node_connected_component(
            test_graph, "Server0"
        )

        impacted = set(test_graph.nodes()) - reachable

        connected = nx.is_connected(test_graph)

        results.append({
            "name": scenario_name,
            "failures": valid_failures,
            "reachable": len(reachable),
            "impacted": len(impacted),
            "connected": connected
        })

    if not results:
        print("\nNo valid scenarios to compare.")
        return

    print("\nCOMPARISON RESULTS:")

    print(
        f"\n{'Scenario':<20}"
        f"{'Failures':<12}"
        f"{'Reachable':<12}"
        f"{'Impacted':<12}"
        f"{'Status'}"
    )

    print("-" * 70)

    for result in results:

        status = (
            "CONNECTED"
            if result["connected"]
            else "DISCONNECTED"
        )

        print(
            f"{result['name']:<20}"
            f"{result['failures']:<12}"
            f"{result['reachable']:<12}"
            f"{result['impacted']:<12}"
            f"{status}"
        )

    highest_impact = max(
        results,
        key=lambda item: item["impacted"]
    )

    print("\nMOST IMPACTFUL SCENARIO:")
    print(highest_impact["name"])
    print(f"Impacted Devices: {highest_impact['impacted']}")

    print("\nScenario comparison completed.")
