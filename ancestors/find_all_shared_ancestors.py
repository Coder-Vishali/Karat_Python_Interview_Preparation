'''
Graph / Dependency Resolution (Highly Expected)
In Agentic AI and data engineering, you frequently deal with task execution orders and dependencies (like DAGs in Airflow or tool-calling sequences in Agentic frameworks). Karat loves to test this using simple directed graph or parent-child relationship problems.

The Problem: Find All Shared Ancestors
Prompt: You are given a list of parent-child relationships, where each dependency is represented as a pair [parent, child]. Write a function that takes two individuals and returns True if they share at least one common ancestor, and False otherwise.


It tests your ability to model real-world relationships as graphs, traverse them using standard search algorithms (BFS/DFS), and use sets for clean intersection logic.
'''

parent_child_pairs = [
    [1, 3], [2, 3], [3, 6], [5, 6], [5, 7], [4, 5], [15, 21]
]

# Example: Do 6 and 7 share an ancestor? 
# Ancestors of 6: 3, 5, 1, 2, 4 (since 5's parent is 4, etc.)
# Ancestors of 7: 5, 4
# They share 5 and 4. Output: True
'''
The Strategy
Map children to parents: Build an adjacency list mapping each child to their direct parents.

Find all ancestors for both individuals: Perform a Depth-First Search (DFS) or Breadth-First Search (BFS) upward through the graph to collect all ancestors for Node A, and do the same for Node B.

Compare sets: If the intersection of the two ancestor sets is not empty, they share a common ancestor.'
'''

from collections import defaultdict

def share_common_ancestor(pairs, node_1, node_2):
    # Step 1: Build the adjacency list (child -> List of parents)
    parents_map = defaultdict(list)
    for parent, child in pairs:
        parents_map[child].append(parent)
        
    print("parents_map", parents_map)
    
    # step 2: Helper function to perform DFS/ BFS to find all ancestors
    def get_all_ancestors(node):
        visited = set()
        queue = [node]
        
        while queue:
            print("queue", queue)  
            current = queue.pop(0) 
            print("current", current)  
            print("parents_map[current]", parents_map[current])   
            for parent in parents_map[current]:
                print("parent", parent)
                if parent not in visited:
                    visited.add(parent)
                    print("visited", visited)
                    queue.append(parent)
                    print("queue", queue)
        return visited
    
    # Step 2: Get ancestors for both nodes
    ancestors1 = get_all_ancestors(node_1)
    ancestors2 = get_all_ancestors(node_2)
    
    print("ancestors1", ancestors1)
    print("ancestors2", ancestors2)
    
    print((ancestors1 & ancestors2))
    
    # Step 3: Find if there is any intersection using set operator '&'
    return len(ancestors1 & ancestors2) > 0
            
        
    
shared = share_common_ancestor(parent_child_pairs,6,7)

print(shared)