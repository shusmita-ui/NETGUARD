# NETGUARD – Intelligent Network Failure Simulation, Resilience and Risk Analysis System

## 1. Project Overview

NETGUARD is an intelligent network analysis and simulation system designed to study network failures, evaluate network resilience, identify critical network components, and analyze network recovery.

The project combines a network design created using **Cisco Packet Tracer** with a **Python-based graph simulation engine** developed using NetworkX and Matplotlib.

It helps users understand how link failures affect network connectivity, identify impacted devices, compare different failure scenarios, and visualize network conditions.

## 2. Problem Statement

Network failures can interrupt communication between devices and affect the availability of network services.

Identifying critical links, understanding failure impact, and evaluating recovery possibilities are important tasks in network management.

NETGUARD addresses these challenges through graph-based network modeling and failure simulation. It provides an interactive way to analyze network connectivity, resilience, risks, and recovery behavior.

## 3. Project Objectives

- Design a network topology using Cisco Packet Tracer.
- Represent network devices and connections using Python and NetworkX.
- Simulate single and multiple link failures.
- Identify devices affected by network failures.
- Analyze network resilience and critical components.
- Find alternative communication paths.
- Evaluate network risks.
- Simulate network recovery by restoring failed links.
- Monitor the simulated network state.
- Compare multiple network failure scenarios.
- Visualize network topology and changes in link status.

## 4. Project Architecture

NETGUARD consists of two main components:

### A. Network Design – Cisco Packet Tracer

Cisco Packet Tracer is used to create and test the network topology.

The network includes:

- 2 Routers
- 6 Switches
- 1 Server
- 8 PCs

**Total Devices:** 17

**Total Links:** 16

The Packet Tracer project demonstrates network connectivity and practical link failure and restoration testing.

### B. Python Simulation Engine

The Python Engine models the network as an undirected graph using NetworkX.

- Network devices are represented as graph nodes.
- Network connections are represented as graph edges.
- Removing an edge simulates a link failure.
- Adding an edge simulates link restoration.
- Graph connectivity is used to identify affected devices.

The Python Engine provides different analysis and visualization features through a menu-driven interface.

*Note: The Python Engine performs graph-based simulation. It does not directly monitor physical network devices in real time.*

## 5. Main Features

NETGUARD provides the following 11 menu options:

| No. | Feature | Description |
|---|---|---|
| 1 | Network Topology Overview | Displays network devices, links, and connectivity. |
| 2 | Dynamic Failure Impact Analysis | Simulates a link failure and identifies affected devices. |
| 3 | Network Resilience Analysis | Evaluates network resilience and identifies critical components. |
| 4 | Alternate Path Analysis | Checks whether an alternative path exists between devices after a failure. |
| 5 | Network Risk Assessment | Evaluates network risks based on critical links and devices. |
| 6 | Network Recovery Analysis | Simulates restoration of failed network links. |
| 7 | Network State Monitoring | Displays active links, failed links, connectivity, and health status. |
| 8 | Multiple Link Failure Analysis | Simulates multiple link failures and analyzes their combined impact. |
| 9 | Failure Scenario Comparison | Compares different failure scenarios and identifies the most impactful scenario. |
| 10 | Dynamic Network Topology Visualization | Generates visual representations of active and failed network links. |
| 11 | Exit | Closes the application. |

### Additional Functionality: Event Logging

NETGUARD also includes an event logging module that records network failure and recovery events in a CSV file for reference and analysis.

## 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| NetworkX | Graph modeling and network analysis |
| Matplotlib | Network topology visualization |
| CSV | Event logging and record storage |
| Cisco Packet Tracer | Network design and practical testing |

## 7. Project Folder Structure

```text
NETGUARD/
│
├── README.md
│
├── Documentation/
│   └── NETGUARD_Project_Report.pdf
│
├── Network_Design/
│   └── NETGUARD_Topology.png
│
├── Packet_Tracer/
│   └── NETGUARD.pkt
│
├── Python_Engine/
│   ├── main.py
│   ├── topology.py
│   ├── failure_analysis.py
│   ├── resilience_analysis.py
│   ├── path_analysis.py
│   ├── risk_assessment.py
│   ├── recovery_analysis.py
│   ├── network_monitor.py
│   ├── multiple_failure_analysis.py
│   ├── scenario_comparison.py
│   ├── topology_visualization.py
│   ├── event_logger.py
│   ├── failure_logs.csv
│   ├── NETGUARD_Topology.png
│   ├── Dynamic_Failure_Topology.png
│   └── Dynamic_Recovery_Topology.png
│
└── Test_Results/
    ├── Normal ping success.png
    ├── Uplink restore 0% loss.png
    └── Uplink shutdown 100% loss.png
```

## 8. Installation and Execution

### Prerequisites

Make sure the following are installed:

- Python 3
- Visual Studio Code or any Python-compatible IDE
- Required Python libraries

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project

```bash
cd NETGUARD/Python_Engine
```

### Step 3: Install Required Libraries

```bash
pip install networkx matplotlib
```

### Step 4: Run the Application

```bash
python main.py
```

The NETGUARD menu will appear in the terminal.

## 9. Testing and Results

The project was tested using both Cisco Packet Tracer and the Python simulation engine.

### Packet Tracer Testing

The following practical tests were performed:

**1. Normal Network Connectivity**

Verified successful communication between network devices using ping.

**2. Uplink Failure**

Simulated an uplink shutdown and observed 100% packet loss in the tested communication path.

**3. Uplink Restoration**

Restored the uplink and verified successful communication with 0% packet loss in the tested ping result.

### Python Engine Testing

The Python Engine was tested with different network failure scenarios.

Examples of observed results:

- Original topology: 17 devices and 16 links.
- Single link failure: 14 reachable devices and 3 impacted devices in the tested scenario.
- Multiple link failures: 11 reachable devices and 6 impacted devices in the tested scenario.
- Recovery simulation: restored connectivity to all 17 devices in the tested scenario.
- Scenario comparison: identified the scenario with the highest network impact.

The results depend on the selected failure links and the current graph state.

## 10. Limitations

- The Python Engine uses graph-based simulation rather than direct physical network monitoring.
- The simulation operates on the predefined network topology.
- Failure analysis depends on the links selected by the user.
- The system does not currently perform automatic failure detection on physical network devices.
- Packet Tracer testing and Python graph simulation are separate project components.

## 11. Future Scope

The project can be extended with:

- Live network monitoring using SNMP.
- Integration with real network devices.
- Automated failure detection and alerts.
- Network performance monitoring.
- Advanced network visualization.
- Web-based monitoring dashboard.
- Automated network recovery mechanisms.
- More advanced risk analysis.

## 12. Learning Outcomes

Through this project, practical knowledge was gained in:

- Computer networking concepts.
- Network topology design.
- Cisco Packet Tracer.
- Python programming.
- Graph theory and NetworkX.
- Network failure simulation.
- Network resilience and risk analysis.
- Network troubleshooting.
- Data visualization and event logging.

## 13. Conclusion

NETGUARD demonstrates how network topology modeling, graph-based simulation, and practical network testing can be combined to understand network failures and their impact.

It provides multiple tools for analyzing connectivity, identifying critical network components, comparing failure scenarios, visualizing network conditions, and simulating recovery.

The project offers a practical learning experience in advanced networking, network analysis, and Python-based simulation.

---

**Project Name:** NETGUARD  
**Project Domain:** Advanced Networking  
**Core Technologies:** Python, NetworkX, Matplotlib, Cisco Packet Tracer