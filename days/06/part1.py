import networkx as nx
import matplotlib.pyplot as plt

FILE = "input.txt"

G = nx.Graph()

with open(FILE) as f:
    instructions = [x.split("-") for x in [x.strip() for x in f.readlines()]]
    
for inst in instructions:
    source, sinks = inst
    for sink in sinks.split(","):
        G.add_edge(source, sink)            # i don't know why i named them source sink i'm applied math pilled

dict_graph = dict(G.degree)

# find the corners (by finding the degree 2 nodes)
#  x              x
#                 
#                 
#                        
#  x              x

nodes_deg_2 = [v for v, d in G.degree if d == 2]        # claude gave me this formula because I asked if networkx exposes all nodes of degree n and it said no but here's this
print(nodes_deg_2)

# find two opposing edges

# played around with the shortest path lengths here until i found 2 that were the same length & as short as possible
# so that i could be sure they were actually opposite from each other
# (instead of e.g. kitty corners)

# you could automate this (i did in part 2 for reasons) but looking at the output is easier

edge1 = nx.shortest_path(G, nodes_deg_2[0], nodes_deg_2[1])
edge2 = nx.shortest_path(G, nodes_deg_2[2], nodes_deg_2[3])

print("edge 1", len(edge1))
print("edge 2", len(edge2))

# find the midpoint of the edges
#  x ------------ x
#                
#                
#                       
#  x -------------x



# find the midpoint of the edges
#  x ----- x ---- x
#  |              |
#  |              |
#  |              |       
#  x ----- x -----x

midpt1 = edge1[len(edge1)//2]
midpt2 = edge2[len(edge2)//2]


# find the centerline 
#  x ----- x ---- x
#  |       |      |
#  |       |      |
#  |       |      |       
#  x ----- x -----x

centerline = nx.shortest_path(G, midpt1, midpt2)

# find the centerline midpoint (the center)
#  x ----- x ---- x
#  |       |      |
#  |       x      |
#  |       |      |       
#  x ----- x -----x


center = centerline[len(centerline)//2]
print(center)
