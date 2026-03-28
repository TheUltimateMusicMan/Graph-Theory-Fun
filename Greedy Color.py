# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 09:30:35 2026

@author: Scott
"""

import Graphs
from random import randint


def shuffle(sequence, start_index = 0):
    
    sequence_length = len(sequence)
    new_sequence = []
    for i in range(start_index - 1):
        new_sequence.append(sequence[i])
    
    for i in range(start_index, sequence_length):
        new_sequence.append(sequence(randint(start_index, len(sequence))))

    return new_sequence

def make_color_map(graph):
    
    color_map = {} # maps individual vertices to colors
    
    V, E = graph
    
    for v in V:
        color_map[v] = None
    
    return color_map


def explore_more(graph, coloring, largest_ind_num, best_coloring, sequence, depth, max_depth, attempts):
    
    # find largest independent set
    largest_ind_set = graph.inv_coloring[0]
    largest_ind_num[0] = len(largest_ind_set)
    # then branch out.
    
    if depth < max_depth: # before reaching maximum depth, go deeper
        for i in range(attempts):
            sequence = shuffle(sequence, largest_ind_num[0])
            coloring = Graphs.greedy_color(sequence = None, adjacency = graph.adjacency, coloring = coloring)
            explore_more(graph, coloring, largest_ind_num, best_coloring, sequence, depth + 1, max_depth, attempts)
            
    else: # at max depth
        if largest_ind_num[0] < len(graph.coloring): # find the coloring with the largest set for color 0
            largest_ind_num[0] = len(graph.coloring)
            best_coloring = [graph.coloring, graph.inv_coloring]


def find_large_independent_set(graph, branches, attempts, max_depth):
    
    best_coloring = [graph.coloring, graph.inv_coloring]
    
    V, E = graph.vertices, graph.edges
    
    for i in range(branches):
        
        depth = 0
    
        largest_ind_num = [0]
        sequence = shuffle(list(V)) # shuffle entire vertex sequence
        
        coloring = Graphs.graph.greedy_color(sequence = sequence) # first coloring
        
        #now find the largest independent set and erase colors of all vertices not in this independent set.
        
        largest_ind_set = graph.inv_coloring[0] # the lowest color is the most common by Greedy Coloring logic
        
        largest_ind_num[0] = len(largest_ind_set)
        
        explore_more(graph, coloring,largest_ind_num, best_coloring, sequence, depth + 1, max_depth, attempts)
    


V = ()
E = ()

G = Graphs.graph((V, E))

color_map = make_color_map(G)


