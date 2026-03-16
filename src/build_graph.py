import networkx as nx

G = nx.Graph()

claim = "Battery Claim"
test = "Lab Test LT-101"
component = "Lithium Battery Model A"

G.add_node(claim, type="Claim")
G.add_node(test, type="Test")
G.add_node(component, type="Component")

G.add_edge(claim, test, relation="supported_by")
G.add_edge(test, component, relation="performed_on")