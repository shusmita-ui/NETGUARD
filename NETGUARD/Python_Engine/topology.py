import networkx as nx

# NETGUARD Network Topology
G = nx.Graph()

# Network Devices
devices = {
    "Router0": "Router",
    "Router1": "Router",

    "Switch0": "Core Switch",
    "Switch1": "Core Switch",

    "Switch2": "Access Switch",
    "Switch3": "Access Switch",
    "Switch4": "Access Switch",
    "Switch5": "Access Switch",

    "Server0": "Server",

    "PC0": "PC",
    "PC1": "PC",
    "PC2": "PC",
    "PC3": "PC",
    "PC4": "PC",
    "PC5": "PC",
    "PC6": "PC",
    "PC7": "PC"
}

# Add Devices
for device, device_type in devices.items():
    G.add_node(device, device_type=device_type)

# Physical Network Connections
links = [
    ("Router0", "Switch0"),
    ("Router1", "Switch1"),

    ("Switch0", "Switch1"),

    ("Switch0", "Switch2"),
    ("Switch0", "Switch3"),

    ("Switch1", "Switch4"),
    ("Switch1", "Switch5"),

    ("Switch0", "Server0"),

    ("Switch2", "PC0"),
    ("Switch2", "PC1"),

    ("Switch3", "PC2"),
    ("Switch3", "PC3"),

    ("Switch4", "PC4"),
    ("Switch4", "PC5"),

    ("Switch5", "PC6"),
    ("Switch5", "PC7")
]

G.add_edges_from(links)