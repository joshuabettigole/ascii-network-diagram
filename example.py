from network_ascii import star_diagram

if __name__ == "__main__":
    print("\n[2 nodes]\n")
    nodes2 = [
        {"label": "Router, eth0", "vlan": 100, "connection": "CIR-100"},
        {"label": "Router, eth0", "vlan": 100, "connection": "CIR-100"},
    ]
    
    star_diagram(nodes2, title="2 Node Star Diagram")

    print("\n[3 nodes]\n")
    nodes3 = [
        {"label": "Router, eth0", "vlan": 200, "connection": "CIR-200"},
        {"label": "Router, eth0", "vlan": 201, "connection": "CIR-201"},
        {"label": "Router, eth0", "vlan": 202, "connection": "CIR-202"},
    ]
    
    star_diagram(nodes3, title="3 Node Star Diagram")

    print("\n[4 nodes]\n")
    nodes4 = [
        {"label": "Router, eth0", "vlan": 300, "connection": "CIR-300"},
        {"label": "Router, eth0", "vlan": 300, "connection": "CIR-301"},
        {"label": "Router, eth0", "vlan": 300, "connection": "CIR-302"},
        {"label": "Router, eth0", "vlan": 300, "connection": "CIR-303"},
    ]
    
    star_diagram(nodes4, title="4 Node Star Diagram")

    print("\n[5 nodes]\n")
    nodes5 = [
        {"label": "RouterA, Port1", "vlan": 500, "connection": "CIR-500"},
        {"label": "RouterB, Port2", "vlan": 500, "connection": "CIR-500"},
        {"label": "RouterC, Port3", "vlan": 500, "connection": "CIR-500"},
        {"label": "RouterD, Port4", "vlan": 500, "connection": "CIR-500"},
        {"label": "RouterE, Port5", "vlan": 500, "connection": "CIR-500"},
    ]
    
    star_diagram(nodes5, title="5 Node Star Diagram")

    print("\n[6 nodes]\n")
    nodes6 = [
        {"label": "Router, eth0", "vlan": 600, "connection": "CIR-600"},
        {"label": "Router, eth0", "vlan": 600, "connection": "CIR-600"},
        {"label": "Router, eth0", "vlan": 600, "connection": "CIR-600"},
        {"label": "Router, eth0", "vlan": 600, "connection": "CIR-600"},
        {"label": "Router, eth0", "vlan": 600, "connection": "CIR-600"},
        {"label": "Router, eth0", "vlan": 600, "connection": "CIR-600"},
    ]
    
    star_diagram(nodes6, title="6 Node Star Diagram")

    print("\n[7 nodes]\n")
    nodes7 = [
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
        {"label": "Router, eth0", "vlan": 700, "connection": "CIR-700"},
    ]
    
    star_diagram(nodes7, title="7 Node Star Diagram")

    print("\n[8 nodes]\n")
    nodes8 = [
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
        {"label": "Router, eth0", "vlan": 800, "connection": "CIR-800"},
    ]
    
    star_diagram(nodes8, title="8 Node Star Diagram")

    print("\n[9 nodes]\n")
    nodes9 = [
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
        {"label": "Router, eth0", "vlan": 900, "connection": "CIR-900"},
    ]
    
    star_diagram(nodes9, title="9 Node Star Diagram")

    print("\n[10 nodes]\n")
    nodes10 = [
        {"label": "Router, eth0", "vlan": 1000, "connection": "CIR-1000"},
        {"label": "Router, eth0", "vlan": 1001, "connection": "CIR-1001"},
        {"label": "Router, eth0", "vlan": 1002, "connection": "CIR-1002"},
        {"label": "Router, eth0", "vlan": 1003, "connection": "CIR-1003"},
        {"label": "Router, eth0", "vlan": 1004, "connection": "CIR-1004"},
        {"label": "Router, eth0", "vlan": 1005, "connection": "CIR-1005"},
        {"label": "Router, eth0", "vlan": 1006, "connection": "CIR-1006"},
        {"label": "Router, eth0", "vlan": 1007, "connection": "CIR-1007"},
        {"label": "Router, eth0", "vlan": 1008, "connection": "CIR-1008"},
        {"label": "Router, eth0", "vlan": 1009, "connection": "CIR-1009"},
    ]
    
    star_diagram(nodes10, title="10 Node Star Diagram")

    print("\n[11 nodes]\n")
    nodes11 = [
        {"label": "Router, eth0", "vlan": 1100, "connection": "CIR-1100"},
        {"label": "Router, eth0", "vlan": 1101, "connection": "CIR-1101"},
        {"label": "Router, eth0", "vlan": 1102, "connection": "CIR-1102"},
        {"label": "Router, eth0", "vlan": 1103, "connection": "CIR-1103"},
        {"label": "Router, eth0", "vlan": 1104, "connection": "CIR-1104"},
        {"label": "Router, eth0", "vlan": 1105, "connection": "CIR-1105"},
        {"label": "Router, eth0", "vlan": 1106, "connection": "CIR-1106"},
        {"label": "Router, eth0", "vlan": 1107, "connection": "CIR-1107"},
        {"label": "Router, eth0", "vlan": 1108, "connection": "CIR-1108"},
        {"label": "Router, eth0", "vlan": 1109, "connection": "CIR-1109"},
        {"label": "Router, eth0", "vlan": 1110, "connection": "CIR-1110"},
    ]
    
    star_diagram(nodes11, title="11 Node Star Diagram")

    print("\n[12 nodes]\n")
    nodes12 = [
        {"label": "Router, eth0", "vlan": 1200, "connection": "CIR-1200"},
        {"label": "Router, eth0", "vlan": 1201, "connection": "CIR-1201"},
        {"label": "Router, eth0", "vlan": 1202, "connection": "CIR-1202"},
        {"label": "Router, eth0", "vlan": 1203, "connection": "CIR-1203"},
        {"label": "Router, eth0", "vlan": 1204, "connection": "CIR-1204"},
        {"label": "Router, eth0", "vlan": 1205, "connection": "CIR-1205"},
        {"label": "Router, eth0", "vlan": 1206, "connection": "CIR-1206"},
        {"label": "Router, eth0", "vlan": 1207, "connection": "CIR-1207"},
        {"label": "Router, eth0", "vlan": 1208, "connection": "CIR-1208"},
        {"label": "Router, eth0", "vlan": 1209, "connection": "CIR-1209"},
        {"label": "Router, eth0", "vlan": 1210, "connection": "CIR-1210"},
        {"label": "Router, eth0", "vlan": 1211, "connection": "CIR-1211"},
    ]
    
    star_diagram(nodes12, title="12 Node Star Diagram")
