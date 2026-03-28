# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 14:28:10 2025

@author: Scott
"""


def other_endpoint(edge, first_endpoint):
    
    if edge[0] == first_endpoint:
        return edge[1]
    else:
        return edge[0]


def explore_next(vertex, color_map, vertices,\
                 edges, explored_vertices, bipartite_status, color):
    """vertex is the current vertex, prev_vertex is the last vertex in the
    path chain, color_map is the bipartite coloring of the graph, vertices
    is the set of unexplored vertices, edges is the set of edges, and
    bipartite_status contains the bipartite status for all stacks to see.
    color is 1 or -1."""
    
    #color the current vertex.
    #find all neighbors of the vertex that is not the previous vertex.
    
    color_map[vertex] = color
    
    if vertex not in explored_vertices: # prevent multiple paths reaching this vertex so the vertex is only added once
        explored_vertices.append(vertex)
    
    neighbors = []
    for edge in edges:
        
        if vertex in edge:
            neighbor = other_endpoint(edge, vertex)
        
            #if the neighbor is unexplored (still in vertices) and is not the previous
            #vertex, add it to the list of neighbors.
            #otherwise, if the neighbor is explored (not in vertices)
                #check the color of that vertex on
                #color_map. If the color is the same as current color, make
                #bipartute status false and return None to end this stack.
        
            if neighbor not in explored_vertices:
                neighbors.append(neighbor)
            
            else:
                if color_map[neighbor] == color: # adjacent to vertex of same color
                    bipartite_status[0] = False
                    return None
    
    #if no unexplored neighbors are found, delete the current vertex and end this stack
    
    if len(neighbors) == 0:
        vertices.remove(vertex)
        return None
    
    #for each neighbor:
        #if bipartite_status is false, end this stack now.
            
        #call next stack explore_next with neighbor as the next vertex,
        #current vertex as the previous vertex, same color map, vertices,
        #edges, bipartite status, and opposite color.
    
    for neighbor in neighbors:
        if not bipartite_status[0]:
            return None
        
        explore_next(neighbor, color_map, vertices, \
                     edges, explored_vertices, bipartite_status, -color)
        
    #delete current vertex
    vertices.remove(vertex)


def check_bipartite(graph):
    vertices, edges = graph
    
    color_map = {}
    for vertex in vertices:
        color_map[vertex] = 0 # assign no color to color_map
    
    bipartite_status = [True] # pass by reference for a function-modifiable boolean
    
    while len(vertices) > 0 and bipartite_status[0]: # repeat until all components are visited
    
        vertex = vertices[0] # start in a component
        explored_vertices = []
        explore_next(vertex, color_map, vertices, edges,\
                     explored_vertices, bipartite_status, 1)
    
    return bipartite_status[0]
    
#print(check_bipartite((["v1", "v2", "v3", "v4", "v5"], [("v1", "v2"), ("v2", "v3"), ("v3", "v4"), ("v4", "v5")])))
print(check_bipartite((['v0', 'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10', 'v11', 'v12', 'v13', 'v14', 'v15', 'v16', 'v17', 'v18', 'v19', 'v20', 'v21', 'v22', 'v23', 'v24', 'v25', 'v26', 'v27', 'v28', 'v29', 'v30', 'v31', 'v32', 'v33', 'v34', 'v35', 'v36', 'v37', 'v38', 'v39', 'v40', 'v41', 'v42', 'v43', 'v44', 'v45', 'v46', 'v47', 'v48', 'v49', 'v50', 'v51', 'v52', 'v53', 'v54', 'v55', 'v56', 'v57', 'v58', 'v59', 'v60', 'v61', 'v62', 'v63', 'v64', 'v65', 'v66', 'v67', 'v68', 'v69', 'v70', 'v71', 'v72', 'v73', 'v74', 'v75', 'v76', 'v77', 'v78', 'v79', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85', 'v86', 'v87', 'v88', 'v89', 'v90', 'v91', 'v92', 'v93', 'v94', 'v95', 'v96', 'v97', 'v98', 'v99'],
[('v0', 'v1'), ('v0', 'v2'), ('v1', 'v3'), ('v0', 'v4'), ('v1', 'v5'), ('v1', 'v6'), ('v5', 'v7'), ('v1', 'v8'), ('v8', 'v9'), ('v1', 'v10'), ('v2', 'v11'), ('v3', 'v12'), ('v9', 'v13'), ('v6', 'v14'), ('v13', 'v15'), ('v15', 'v16'), ('v15', 'v17'), ('v3', 'v18'), ('v7', 'v19'), ('v0', 'v20'), ('v20', 'v21'), ('v15', 'v22'), ('v21', 'v23'), ('v8', 'v24'), ('v4', 'v25'), ('v13', 'v26'), ('v14', 'v27'), ('v23', 'v28'), ('v16', 'v29'), ('v1', 'v30'), ('v22', 'v31'), ('v18', 'v32'), ('v23', 'v33'), ('v7', 'v34'), ('v20', 'v35'), ('v35', 'v36'), ('v29', 'v37'), ('v36', 'v38'), ('v33', 'v39'), ('v15', 'v40'), ('v1', 'v41'), ('v26', 'v42'), ('v36', 'v43'), ('v40', 'v44'), ('v33', 'v45'), ('v27', 'v46'), ('v36', 'v47'), ('v3', 'v48'), ('v36', 'v49'), ('v26', 'v50'), ('v35', 'v51'), ('v22', 'v52'), ('v19', 'v53'), ('v41', 'v54'), ('v42', 'v55'), ('v39', 'v56'), ('v5', 'v57'), ('v40', 'v58'), ('v44', 'v59'), ('v23', 'v60'), ('v34', 'v61'), ('v29', 'v62'), ('v28', 'v63'), ('v11', 'v64'), ('v31', 'v65'), ('v27', 'v66'), ('v19', 'v67'), ('v42', 'v68'), ('v61', 'v69'), ('v59', 'v70'), ('v34', 'v71'), ('v10', 'v72'), ('v34', 'v73'), ('v41', 'v74'), ('v14', 'v75'), ('v1', 'v76'), ('v6', 'v77'), ('v28', 'v78'), ('v63', 'v79'), ('v35', 'v80'), ('v68', 'v81'), ('v64', 'v82'), ('v65', 'v83'), ('v70', 'v84'), ('v81', 'v85'), ('v38', 'v86'), ('v39', 'v87'), ('v42', 'v88'), ('v67', 'v89'), ('v62', 'v90'), ('v10', 'v91'), ('v64', 'v92'), ('v59', 'v93'), ('v43', 'v94'), ('v20', 'v95'), ('v8', 'v96'), ('v11', 'v97'), ('v20', 'v98'), ('v23', 'v99')])))
      #print(check_bipartite(([str(i) for i in range(1, 21)], [
    #("1", "2"), ("1", "3"), ("2", "4"), ("2", "5"), ("3", "6"), 
    #("3", "7"), ("4", "8"), ("4", "9"), ("5", "10"), ("5", "11"), 
    #("6", "12"), ("6", "13"), ("7", "14"), ("7", "15"), ("8", "16"),
    #("9", "17"), ("10", "18"), ("11", "19"), ("12", "20")
#])
#))

#print(check_bipartite((
 #['v0', 'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10', 'v11', 'v12', 'v13', 'v14', 'v15', 'v16', 'v17', 'v18', 'v19', 'v20', 'v21', 'v22', 'v23', 'v24', 'v25', 'v26', 'v27', 'v28', 'v29', 'v30', 'v31', 'v32', 'v33', 'v34', 'v35', 'v36', 'v37', 'v38', 'v39', 'v40', 'v41', 'v42', 'v43', 'v44', 'v45', 'v46', 'v47', 'v48', 'v49', 'v50', 'v51', 'v52', 'v53', 'v54', 'v55', 'v56', 'v57', 'v58', 'v59', 'v60', 'v61', 'v62', 'v63', 'v64', 'v65', 'v66', 'v67', 'v68', 'v69', 'v70', 'v71', 'v72', 'v73', 'v74', 'v75', 'v76', 'v77', 'v78', 'v79', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85', 'v86', 'v87', 'v88', 'v89', 'v90', 'v91', 'v92', 'v93', 'v94', 'v95', 'v96', 'v97', 'v98', 'v99'],
 #[('v0', 'v1'), ('v0', 'v2'), ('v0', 'v3'), ('v1', 'v3'), ('v0', 'v4'), ('v1', 'v5'), ('v1', 'v6'), ('v5', 'v7'), ('v1', 'v8'), ('v8', 'v9'), ('v1', 'v10'), ('v2', 'v11'), ('v3', 'v12'), ('v9', 'v13'), ('v6', 'v14'), ('v13', 'v15'), ('v15', 'v16'), ('v15', 'v17'), ('v3', 'v18'), ('v7', 'v19'), ('v0', 'v20'), ('v20', 'v21'), ('v15', 'v22'), ('v21', 'v23'), ('v8', 'v24'), ('v4', 'v25'), ('v13', 'v26'), ('v14', 'v27'), ('v23', 'v28'), ('v16', 'v29'), ('v1', 'v30'), ('v22', 'v31'), ('v18', 'v32'), ('v23', 'v33'), ('v7', 'v34'), ('v20', 'v35'), ('v35', 'v36'), ('v29', 'v37'), ('v36', 'v38'), ('v33', 'v39'), ('v15', 'v40'), ('v1', 'v41'), ('v26', 'v42'), ('v36', 'v43'), ('v40', 'v44'), ('v33', 'v45'), ('v27', 'v46'), ('v36', 'v47'), ('v3', 'v48'), ('v36', 'v49'), ('v26', 'v50'), ('v35', 'v51'), ('v22', 'v52'), ('v19', 'v53'), ('v41', 'v54'), ('v42', 'v55'), ('v39', 'v56'), ('v5', 'v57'), ('v40', 'v58'), ('v44', 'v59'), ('v23', 'v60'), ('v34', 'v61'), ('v29', 'v62'), ('v28', 'v63'), ('v11', 'v64'), ('v31', 'v65'), ('v27', 'v66'), ('v19', 'v67'), ('v42', 'v68'), ('v61', 'v69'), ('v59', 'v70'), ('v34', 'v71'), ('v10', 'v72'), ('v34', 'v73'), ('v41', 'v74'), ('v14', 'v75'), ('v1', 'v76'), ('v6', 'v77'), ('v28', 'v78'), ('v63', 'v79'), ('v35', 'v80'), ('v68', 'v81'), ('v64', 'v82'), ('v65', 'v83'), ('v70', 'v84'), ('v81', 'v85'), ('v38', 'v86'), ('v39', 'v87'), ('v42', 'v88'), ('v67', 'v89'), ('v62', 'v90'), ('v10', 'v91'), ('v64', 'v92'), ('v59', 'v93'), ('v43', 'v94'), ('v20', 'v95'), ('v8', 'v96'), ('v11', 'v97'), ('v20', 'v98'), ('v23', 'v99')]
#)))