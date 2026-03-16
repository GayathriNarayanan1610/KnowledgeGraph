import networkx as nx
import matplotlib.pyplot as plt
from src.build_graph import G

plt.figure(figsize=(8,6))
pos = nx.spring_layout(G, seed=42)

# Adding color map
color_map = []
for node in G.nodes(data=True):
    if node[1].get("type") == "Claim":
        color_map.append("lightgreen")
    elif node[1].get("type") == "Test":
        color_map.append("orange")
    else:
        color_map.append("lightblue")

# Draw Graph
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=color_map,
    node_size=2500,
    font_size=10
)

# Draw edge labels
edge_labels = nx.get_edge_attributes(G, "relation")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Evidence Map Knowledge Graph")
plt.show()