high-yield checklist for the Ancestor / Graph category.

Karat uses these exact variations to build their multi-part questions. The secret to cracking them is that Part 1 builds the graph, and Parts 2 and 3 simply query it.

🌳 The Ancestor & Course Graph Master Checklist
1. The Foundation: Find 0 and 1 Parent Nodes (Part 1)
The Goal: Given a list of pairs [parent, child], find all individuals with exactly zero parents and exactly one parent.

The Strategy (In-Degree Counting):

Do not build a complex tree. Treat this as a simple counting problem.

Create a parent_counts = {} dictionary.

Loop through the pairs. For every child, increment their count. For every parent, make sure they are in the dictionary with a default of 0 (if not already there).

Filter the dictionary: individuals with count == 0 have zero parents; count == 1 have exactly one parent.

2. Find Earliest Ancestor / Find Midpoint Course (Part 2)
The Goal: For a given individual, find their furthest ancestor (the top of the family tree). Or, for a sequence of courses, find the exact middle prerequisite course.

The Strategy (Graph Tracking + BFS/DFS):

Build an Adjacency List going UP: Map child -> list of parents or course -> list of prerequisites.

Traverse to find the end: Use standard BFS or DFS starting at the target node. Move upward through the parents.

For Earliest Ancestor: Keep track of your current depth/level. The node at the deepest level with no parents left to explore is your earliest ancestor. If multiple exist at the same deepest level, return any (or follow the specific tie-breaker given).

For Midpoint Course: Traverse the linear course path from start to end to get the full list of courses, then simply return the element at path[len(path) // 2].

3. Find All Shared Ancestors / Has Common Ancestor (Part 3)
The Goal: Given two individuals, determine if they share any common ancestors, or list all of them.

The Strategy (Two Separate Path Collections):

Step 1: Write a small helper function (BFS or DFS) that starts at Person A, moves upward, and collects every single ancestor they have into a Python set().

Step 2: Run the exact same helper function for Person B to collect all of their ancestors into a separate set().

Step 3 (The Magic Link): Find the intersection of the two sets: shared = ancestors_A.intersection(ancestors_B).

If the intersection is not empty, they share an ancestor!

💡 Pro-Tips for Tomorrow's Interview
Direction Matters: When building your adjacency list, always ask yourself: "Am I moving down from parent to child, or up from child to parent?" For ancestor problems, mapping child -> [parents] makes moving upward incredibly easy.

Cycles: Family trees do not have cycles (you cannot be your own great-grandparent), but Course Graphs might. If the story is about course prerequisites, always include your visited = set() to prevent infinite loops!