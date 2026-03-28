# -*- coding: utf-8 -*-
"""
Created on Fri Oct  3 08:04:47 2025

@author: Scott
"""


from Path_distance_finder import find_shortest_path
from Networks import network

"""
def ford_fulkerson(network, max_tries = 2000):
    
    for edge in network.edges: # reset flow
        network.flow[edge] = 0
    
    for i in range(max_tries):
        
        # find shortest path for augmenting path
        path = find_shortest_path((network.vertices, network.edges), network.source, network.sink)
        
        path_vertices, path_edges = path
        
        if path_vertices == []: # termination, no shortest path found from source to sink
            
            return network
        
        #find and check if this path is flow augmenting
        spare_capacities = [] # finds the spare capacity of each edge (residuals) on the path
        
        for edge in path_edges:
            
            spare_capacity = 0
            
            backwards_edge = edge[::-1]
            
            if edge in network.edges: # forward edge
                spare_capacity = network.capacities[edge] - network.flow[edge]
                
                if spare_capacity == 0:
                    network.edges.remove(edge)
                    
            elif backwards_edge in network.edges: # backward edge
                spare_capacity = network.flow[backwards_edge]
                
                if spare_capacity == 0:
                    network.edges.remove(backwards_edge) # delete any empty backward edges
                
            spare_capacities.append(spare_capacity)
            
        tolerance = min(spare_capacities)
        
        #update flow on path if path is augmenting (tolerance > 0)
        
        if tolerance > 0: # path is flow augmenting
        
            for edge in path_edges:
                backwards_edge = edge[::-1]
                
                if edge in network.edges: # forward edge
                
                    network.flow[edge] += tolerance
                    if network.flow[edge] == network.capacities[edge]: # delete filled edge
                        network.edges.remove(edge)
                        
                elif backwards_edge in network.edges: # backward edge
                
                    network.flow[backwards_edge] -= tolerance 
                    if network.flow[backwards_edge] == network.capacities[backwards_edge]: # delete empty edge
                        network.edges.remove(backwards_edge)
        
    print("Max tries exceeded max try count of " + str(max_tries) + ". Result may not be a maximum flow network.")
    return network
"""


N = network((["s", "v1", "v2", "t"], [("s", "v1"), ("v1", "t"), ("s", "v2"), ("v2", "t")]), "s", "t", {("s", "v1"): 3, ("v1", "t"): 12, ("s", "v2"): 2, ("v2", "t"): 1}, {("s", "v1"): 1, ("v1", "t"): 1, ("s", "v2"): 0, ("v2", "t"): 1})
 
N_2 = network(
    (["s", "u", "v", "x", "y", "t"],
     
     [
      ("s", "u"),
      ("u", "v"),
      ("v", "t"),
      ("s", "x"),
      ("x", "y"),
      ("y", "t"),
      ("v", "x")
      ]),
    
    "s", "t",
    
    {
      ("s", "u"): 2,
      ("u", "v"): 1,
      ("v", "t"): 2,
      ("s", "x"): 2,
      ("x", "y"): 1,
      ("y", "t"): 2,
      ("v", "x"): 1
     },
    
    {
     ("s", "u"): 1,
     ("u", "v"): 1,
     ("v", "t"): 0,
     ("s", "x"): 0,
     ("x", "y"): 1,
     ("y", "t"): 1,
     ("v", "x"): 1
    }
    )
