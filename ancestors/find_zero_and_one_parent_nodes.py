'''
Parent-Child Relationships (The Classic Karat Graph Problem)
This is the absolute most common pattern used by Karat to test your ability to build and traverse custom graphs using basic data structures like HashMaps and HashSets.

1. Part A: Find Zero and One-Parent Nodes
Given a list of parent-child relationships represented as pairs of integers (parent, child), find all individuals who have zero parents and all individuals who have exactly one parent.

Input: parent_child_pairs = [(1, 3), (2, 3), (3, 6), (5, 6), (5, 7), (4, 5), (4, 8), (8, 9)]

Output: [[1, 2, 4], [5, 7, 8, 9]] (Zero parents list, One parent list)

The Approach
Build an In-Degree Map: Use a dictionary to map each unique individual to their count of parents.

Populate the Map: Iterate through the pairs. For every (parent, child):

Ensure the parent exists in our dictionary (initialize to 0 parents if not already present).

Increment the parent count for the child by 1.

Filter the Results: Iterate through the map and split individuals into two lists based on whether their parent count is 0 or 1.

'''

parent_child_pairs = [(1, 3), (2, 3), (3, 6), (5, 6), (5, 7), (4, 5), (4, 8), (8, 9)]

# from collections import defaultdict

# parent_map = defaultdict(list)
# for parent,child in parent_child_pairs:
#     parent_map[child].append(parent)
    
# print(parent_map)

# one_parent_list = []

# for child, parents_list in parent_map.items():
#     # print(parents_list)
#     # Find one parent list
#     if len(parents_list) == 1:
#        one_parent_list.append(child) 
       
# one_parent_list.sort()
# print("one_parent_list", one_parent_list)

# child_list = list(parent_map.keys())
# print("child_list", child_list)

# zero_parent = set()
# # To find zero parent list
# for child, parents_list in parent_map.items():
#     for each_parent in parents_list:
#         if each_parent not in child_list: 
#             zero_parent.add(each_parent)
# print(list(zero_parent))

# Approach 2
'''
The Strategy
This is a frequency-counting and graph-filtering problem.

Track every unique individual in the dataset.

Track how many incoming edges (parents) each individual has.

Filter individuals based on their parent count.
'''

parent_child_pairs = [(1, 3), (2, 3), (3, 6), (5, 6), (5, 7), (4, 5), (4, 8), (8, 9)]
def find_nodes_by_parent_count(parent_child_pairs):
    parent_count = {}
    all_nodes = set()
    
    for parent, child in parent_child_pairs:
        all_nodes.add(parent)
        all_nodes.add(child)
        # Increment the child's parent count
        if child not in parent_count:
            parent_count[child] = 0
        parent_count[child] += 1
        
    zero_parents = []
    one_parent = []
    
    for node in all_nodes:
        count = parent_count.get(node, 0)
        if count == 0:
            zero_parents.append(node)
        elif count == 1:
            one_parent.append(node)
            
    return zero_parents, one_parent

# Time Complexity: O(N) where N is the number of pairs
# Space Complexity: O(P) where P is the number of unique people
