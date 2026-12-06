import networkx as nx
import matplotlib.pyplot as plt

FILE = "input.txt"

G = nx.Graph()

with open(FILE) as f:
    instructions = [x.split("-") for x in [x.strip() for x in f.readlines()]]
    
for inst in instructions:
    source, sinks = inst
    for sink in sinks.split(","):
        G.add_edge(source, sink)

dict_graph = dict(G.degree)

nodes_deg_2 = [v for v, d in G.degree if d == 2]
print(nodes_deg_2)

# played around with the shortest path lengths here until i found 2 that were the same length & as short as possible
# so that i could be sure they were actually opposite from each other
# (instead of e.g. opposite corners)

# you could automate this but looking is easier

edge1 = nx.shortest_path(G, nodes_deg_2[0], nodes_deg_2[1])
edge2 = nx.shortest_path(G, nodes_deg_2[2], nodes_deg_2[3])

print("edge 1", len(edge1))
print("edge 2", len(edge2))

midpt1 = edge1[len(edge1)//2]
midpt2 = edge2[len(edge2)//2]

centerline = nx.shortest_path(G, midpt1, midpt2)
center = centerline[len(centerline)//2]
print(center)
