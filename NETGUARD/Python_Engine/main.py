
import networkx as nx

from topology import G, links
from failure_analysis import analyze_link_failure
from resilience_analysis import analyze_network_resilience
from path_analysis import analyze_alternate_path
from risk_assessment import assess_network_risk
from recovery_analysis import analyze_link_recovery
from network_monitor import monitor_network_state
from multiple_failure_analysis import analyze_multiple_failures
from scenario_comparison import compare_failure_scenarios
from topology_visualization import visualize_network_topology


def display_menu():

    print("\n" + "=" * 50)
    print("       NETGUARD - NETWORK ANALYSIS SYSTEM")
    print("=" * 50)

    print("1. Network Topology Overview")
    print("2. Dynamic Failure Impact Analysis")
    print("3. Network Resilience Analysis")
    print("4. Alternate Path Analysis")
    print("5. Network Risk Assessment")
    print("6. Network Recovery Analysis")
    print("7. Network State Monitoring")
    print("8. Multiple Link Failure Analysis")
    print("9. Failure Scenario Comparison")
    print("10. Dynamic Network Topology Visualization")
    print("11. Exit")

    print("=" * 50)


def topology_overview():

    print("\nNETWORK TOPOLOGY OVERVIEW")

    print(f"Total Devices : {G.number_of_nodes()}")
    print(f"Total Links   : {G.number_of_edges()}")
    print(f"Connected     : {nx.is_connected(G)}")

    print("\nNETWORK DEVICES:")

    for device, data in G.nodes(data=True):
        print(f"{device:<10}: {data['device_type']}")


def dynamic_failure_analysis():

    print("\nAVAILABLE DEVICES:")
    print(", ".join(sorted(G.nodes())))

    device_a = input("\nEnter first device: ").strip()
    device_b = input("Enter second device: ").strip()

    analyze_link_failure(G, device_a, device_b)


def alternate_path_analysis():

    print("\nAVAILABLE DEVICES:")
    print(", ".join(sorted(G.nodes())))

    source = input("\nEnter source device: ").strip()
    destination = input("Enter destination device: ").strip()

    device_a = input("Enter failed link first device: ").strip()
    device_b = input("Enter failed link second device: ").strip()

    analyze_alternate_path(
        G,
        source,
        destination,
        (device_a, device_b)
    )


def network_recovery_analysis():

    print("\nAVAILABLE DEVICES:")
    print(", ".join(sorted(G.nodes())))

    device_a = input("\nEnter restored link first device: ").strip()
    device_b = input("Enter restored link second device: ").strip()

    analyze_link_recovery(G, device_a, device_b)


def multiple_failure_analysis():

    print("\nAVAILABLE DEVICES:")
    print(", ".join(sorted(G.nodes())))

    try:

        count = int(
            input("\nHow many links do you want to simulate as failed? ")
        )

        if count <= 0:
            print("\nEnter a number greater than zero.")
            return

        failed_links = []

        for i in range(count):

            print(f"\nLink Failure {i + 1}")

            device_a = input("Enter first device: ").strip()
            device_b = input("Enter second device: ").strip()

            failed_links.append((device_a, device_b))

        analyze_multiple_failures(G, failed_links)

    except ValueError:

        print("\nInvalid input. Please enter a valid number.")


def failure_scenario_comparison():

    print("\nAVAILABLE DEVICES:")
    print(", ".join(sorted(G.nodes())))

    try:

        scenario_count = int(
            input("\nHow many scenarios do you want to compare? ")
        )

        if scenario_count <= 0:
            print("\nEnter a number greater than zero.")
            return

        scenarios = []

        for i in range(scenario_count):

            scenario_name = f"Scenario {i + 1}"

            print(f"\n{scenario_name}")

            failure_count = int(
                input("How many links fail in this scenario? ")
            )

            if failure_count <= 0:
                print("\nEnter at least one failed link.")
                return

            failed_links = []

            for j in range(failure_count):

                print(f"\nLink Failure {j + 1}")

                device_a = input("Enter first device: ").strip()
                device_b = input("Enter second device: ").strip()

                failed_links.append((device_a, device_b))

            scenarios.append((scenario_name, failed_links))

        compare_failure_scenarios(G, scenarios)

    except ValueError:

        print("\nInvalid input. Please enter a valid number.")


def main():

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-11): ").strip()

        if choice == "1":

            topology_overview()

        elif choice == "2":

            dynamic_failure_analysis()

        elif choice == "3":

            analyze_network_resilience(G)

        elif choice == "4":

            alternate_path_analysis()

        elif choice == "5":

            assess_network_risk(G)

        elif choice == "6":

            network_recovery_analysis()

        elif choice == "7":

            monitor_network_state(G, links)

        elif choice == "8":

            multiple_failure_analysis()

        elif choice == "9":

            failure_scenario_comparison()

        elif choice == "10":

            visualize_network_topology(G, links)

        elif choice == "11":

            print("\nNETGUARD analysis session ended.")
            break

        else:

            print("\nInvalid input. Please enter 1 to 11.")


if __name__ == "__main__":

    main()
