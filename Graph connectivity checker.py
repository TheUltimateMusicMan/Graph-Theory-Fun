# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 11:39:10 2025

@author: Scott
"""

def other_endpoint(edge, first_endpoint):
    
    if edge[0] == first_endpoint:
        return edge[1]
    else:
        return edge[0]


def explore_next(vertex, vertices, edges, explored_vertices):
    """ a recursive nonetype function that explores the graph. Input a
    starting vertex. This is a stack shell running for each vertex currently
    explored in a path from the starting vertex."""
    print("stack")
    print(vertex)
    
    if vertex not in explored_vertices: # prevent multiple paths reaching this vertex so the vertex is only added once
        explored_vertices.append(vertex)
    
    #search all neighbors of vertex
    neighbors = []
    
    for edge in edges:
        
        if vertex in edge:
            
            neighbor = other_endpoint(edge, vertex)
            
            if neighbor not in explored_vertices:
                neighbors.append(neighbor)
        
    #if there are no neighbors of vertex, delete this vertex and return None
    #to end this stack because we reached a leaf.
    
    if len(neighbors) == 0:
        
        return None
    
    
    #otherwise, for each neighbor,
        
        #call the next stack shell explore_next(neighbor).
    
    else:
        for neighbor in neighbors:
            
            explore_next(neighbor, vertices, edges, explored_vertices)
    
    


def check_connectivity(graph):
    """graph is a tuple of two arrays: one of vertices and the other of edges.
    The edge array is an array of tuples containing two vertices."""
    
    vertices = graph[0]
    edges = graph[1]
    explored_vertices = []
    v = vertices[0] #arbitrary vertex from vertices, could be the first one
    explore_next(v, vertices, edges, explored_vertices)
    
    if len(vertices) == len(explored_vertices): # graph is connected
        return True
    else:
        return False
    


#graph format:
#vertices is an array of vertices, which are strings formatted "v1, v2, ... v100, ..."
#edges is an array of 2-tuples containing 2 vertices: ("v1", "v10") is a valid edge.

#print(check_connectivity((
 #['v0', 'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10', 'v11', 'v12', 'v13', 'v14', 'v15', 'v16', 'v17', 'v18', 'v19', 'v20', 'v21', 'v22', 'v23', 'v24', 'v25', 'v26', 'v27', 'v28', 'v29', 'v30', 'v31', 'v32', 'v33', 'v34', 'v35', 'v36', 'v37', 'v38', 'v39', 'v40', 'v41', 'v42', 'v43', 'v44', 'v45', 'v46', 'v47', 'v48', 'v49', 'v50', 'v51', 'v52', 'v53', 'v54', 'v55', 'v56', 'v57', 'v58', 'v59', 'v60', 'v61', 'v62', 'v63', 'v64', 'v65', 'v66', 'v67', 'v68', 'v69', 'v70', 'v71', 'v72', 'v73', 'v74', 'v75', 'v76', 'v77', 'v78', 'v79', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85', 'v86', 'v87', 'v88', 'v89', 'v90', 'v91', 'v92', 'v93', 'v94', 'v95', 'v96', 'v97', 'v98', 'v99'],
 #[('v0', 'v1'), ('v0', 'v2'), ('v0', 'v3'), ('v1', 'v3'), ('v0', 'v4'), ('v1', 'v5'), ('v1', 'v6'), ('v5', 'v7'), ('v1', 'v8'), ('v8', 'v9'), ('v1', 'v10'), ('v2', 'v11'), ('v3', 'v12'), ('v9', 'v13'), ('v6', 'v14'), ('v13', 'v15'), ('v15', 'v16'), ('v15', 'v17'), ('v3', 'v18'), ('v7', 'v19'), ('v0', 'v20'), ('v20', 'v21'), ('v15', 'v22'), ('v21', 'v23'), ('v8', 'v24'), ('v4', 'v25'), ('v13', 'v26'), ('v14', 'v27'), ('v23', 'v28'), ('v16', 'v29'), ('v1', 'v30'), ('v22', 'v31'), ('v18', 'v32'), ('v23', 'v33'), ('v7', 'v34'), ('v20', 'v35'), ('v35', 'v36'), ('v29', 'v37'), ('v36', 'v38'), ('v33', 'v39'), ('v15', 'v40'), ('v1', 'v41'), ('v26', 'v42'), ('v36', 'v43'), ('v40', 'v44'), ('v33', 'v45'), ('v27', 'v46'), ('v36', 'v47'), ('v3', 'v48'), ('v36', 'v49'), ('v26', 'v50'), ('v35', 'v51'), ('v22', 'v52'), ('v19', 'v53'), ('v41', 'v54'), ('v42', 'v55'), ('v39', 'v56'), ('v5', 'v57'), ('v40', 'v58'), ('v44', 'v59'), ('v23', 'v60'), ('v34', 'v61'), ('v29', 'v62'), ('v28', 'v63'), ('v11', 'v64'), ('v31', 'v65'), ('v27', 'v66'), ('v19', 'v67'), ('v42', 'v68'), ('v61', 'v69'), ('v59', 'v70'), ('v34', 'v71'), ('v10', 'v72'), ('v34', 'v73'), ('v41', 'v74'), ('v14', 'v75'), ('v1', 'v76'), ('v6', 'v77'), ('v28', 'v78'), ('v63', 'v79'), ('v35', 'v80'), ('v68', 'v81'), ('v64', 'v82'), ('v65', 'v83'), ('v70', 'v84'), ('v81', 'v85'), ('v38', 'v86'), ('v39', 'v87'), ('v42', 'v88'), ('v67', 'v89'), ('v62', 'v90'), ('v10', 'v91'), ('v64', 'v92'), ('v59', 'v93'), ('v43', 'v94'), ('v20', 'v95'), ('v8', 'v96'), ('v11', 'v97'), ('v20', 'v98'), ('v23', 'v99')]
#)))

print(check_connectivity((['v0', 'v1', 'v2', 'v3', 'v4', 'v5', 'v6', 'v7', 'v8', 'v9', 'v10', 'v11', 'v12', 'v13', 'v14', 'v15', 'v16', 'v17', 'v18', 'v19', 'v20', 'v21', 'v22', 'v23', 'v24', 'v25', 'v26', 'v27', 'v28', 'v29', 'v30', 'v31', 'v32', 'v33', 'v34', 'v35', 'v36', 'v37', 'v38', 'v39', 'v40', 'v41', 'v42', 'v43', 'v44', 'v45', 'v46', 'v47', 'v48', 'v49', 'v50', 'v51', 'v52', 'v53', 'v54', 'v55', 'v56', 'v57', 'v58', 'v59', 'v60', 'v61', 'v62', 'v63', 'v64', 'v65', 'v66', 'v67', 'v68', 'v69', 'v70', 'v71', 'v72', 'v73', 'v74', 'v75', 'v76', 'v77', 'v78', 'v79', 'v80', 'v81', 'v82', 'v83', 'v84', 'v85', 'v86', 'v87', 'v88', 'v89', 'v90', 'v91', 'v92', 'v93', 'v94', 'v95', 'v96', 'v97', 'v98', 'v99'],
[('v0', 'v1'), ('v0', 'v2'), ('v1', 'v3'), ('v0', 'v4'), ('v1', 'v5'), ('v1', 'v6'), ('v5', 'v7'), ('v1', 'v8'), ('v8', 'v9'), ('v1', 'v10'), ('v2', 'v11'), ('v3', 'v12'), ('v9', 'v13'), ('v6', 'v14'), ('v13', 'v15'), ('v15', 'v16'), ('v15', 'v17'), ('v3', 'v18'), ('v7', 'v19'), ('v0', 'v20'), ('v20', 'v21'), ('v15', 'v22'), ('v21', 'v23'), ('v8', 'v24'), ('v4', 'v25'), ('v13', 'v26'), ('v14', 'v27'), ('v23', 'v28'), ('v16', 'v29'), ('v1', 'v30'), ('v22', 'v31'), ('v18', 'v32'), ('v23', 'v33'), ('v7', 'v34'), ('v20', 'v35'), ('v35', 'v36'), ('v29', 'v37'), ('v36', 'v38'), ('v33', 'v39'), ('v15', 'v40'), ('v1', 'v41'), ('v26', 'v42'), ('v36', 'v43'), ('v40', 'v44'), ('v33', 'v45'), ('v27', 'v46'), ('v36', 'v47'), ('v3', 'v48'), ('v36', 'v49'), ('v26', 'v50'), ('v35', 'v51'), ('v22', 'v52'), ('v19', 'v53'), ('v41', 'v54'), ('v42', 'v55'), ('v39', 'v56'), ('v5', 'v57'), ('v40', 'v58'), ('v44', 'v59'), ('v23', 'v60'), ('v34', 'v61'), ('v29', 'v62'), ('v28', 'v63'), ('v11', 'v64'), ('v31', 'v65'), ('v27', 'v66'), ('v19', 'v67'), ('v42', 'v68'), ('v61', 'v69'), ('v59', 'v70'), ('v34', 'v71'), ('v10', 'v72'), ('v34', 'v73'), ('v41', 'v74'), ('v14', 'v75'), ('v1', 'v76'), ('v6', 'v77'), ('v28', 'v78'), ('v63', 'v79'), ('v35', 'v80'), ('v68', 'v81'), ('v64', 'v82'), ('v65', 'v83'), ('v70', 'v84'), ('v81', 'v85'), ('v38', 'v86'), ('v39', 'v87'), ('v42', 'v88'), ('v67', 'v89'), ('v62', 'v90'), ('v10', 'v91'), ('v64', 'v92'), ('v59', 'v93'), ('v43', 'v94'), ('v20', 'v95'), ('v8', 'v96'), ('v11', 'v97'), ('v20', 'v98'), ('v23', 'v99')])))

