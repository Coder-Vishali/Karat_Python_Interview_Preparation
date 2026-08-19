'''he Goal: Write a function that finds the "earliest ancestor" of a given node.

The earliest ancestor is the node at the "highest" level of the tree (furthest distance from the start node).

If there is a tie for the earliest ancestor, return any of them.

If the node has no parents, return -1.

The Strategy
This is a Longest Path problem in a Directed Acyclic Graph (DAG).

Use Breadth-First Search (BFS) to traverse upward through the generations.

Keep track of the depth/distance from the starting node.

The node(s) reached at the maximum depth will be your earliest ancestor.
'''
parent_child_pairs = [
    (1, 3), (2, 3), (3, 6), (5, 6), (5, 7), 
    (4, 5), (4, 8), (4, 9), (9, 11), (15, 9)
]

from collections import defaultdict

child_to_parents = defaultdict(list)
def find_eaerliest_ancestor(parent_child_pairs, start_node):
    #Build graph mapping child to its parents
    for parent, child in parent_child_pairs:
        child_to_parents[child].append(parent)
        
    # If the node has no parents to begin with, return -1
    if start_node not in child_to_parents:
        return -1
    
    # BFS queue stores (current_node, distance_from_start)
    queue = [(start_node,0)]
    visited = {start_node}
    
    max_dist = -1
    earliest_ancestor = -1
    
    while queue:
        curr, dist = queue.pop(0)
        
        # if this node has parents, tranverse to them
        parents = child_to_parents.get(curr,[])
        if not parents:
            # we reached a root node (no known parents)
            if dist > max_dist:
                max_dist = dist
                earliest_ancestor = curr
        else:
            for parent in parents:
                if parent not in visited:
                    visited.add(parent)
                    queue.append((parent, dist +1))
    print(visited)
    return earliest_ancestor           

print(find_eaerliest_ancestor(parent_child_pairs, 11))