'''
Course Paths & Midpoints (Graph & Topological Pruning)
This question appears frequently in Karat's library. It tests how you find paths in a directed acyclic graph (DAG) and perform simple mathematical calculations on those paths.

The Problem: Find the Midpoint Course
Prompt: You are given a list of courses and their prerequisites represented as [prereq, course].

Assuming all courses are part of a single, continuous linear track (no branching paths), find the "midpoint" course of the curriculum. If there is an even number of courses, return the first of the two middle courses.

Why Karat loves this: It is a creative graph traversal problem where you first have to discover the "root" of the graph, build the path sequentially, and calculate the median.
'''
all_courses = [
    ["Calculus", "Linear Algebra"],
    ["Algorithms", "AI Agents"],
    ["Linear Algebra", "Algorithms"],
    ["Data Structures", "Calculus"]
]

# The actual linear path is: 
# Data Structures -> Calculus -> Linear Algebra -> Algorithms -> AI Agents
# Total length = 5 courses. Midpoint (index 2) is: "Linear Algebra"

def find_midpoint_course(pairs):
    # Step 1: Find the start of the path
    # The starting course will have no prerequisites
    
    prereqs = set()
    next_courses = set()
    
    # Map each course to its next course
    graph = {}
    
    for parent, child in pairs:
        graph[parent]= child
        prereqs.add(parent)
        next_courses.add(child)
    
    print("prereqs", prereqs)
    print("next_courses", next_courses)
    
    # Starting node is in preqs but no in next_course
    start_course = list(prereqs-next_courses)[0]
    print(start_course)
    
    
    #Step 2: Reconstruct the full ordered path
    ordered_path = []
    current_course = start_course
    while current_course in graph:
        ordered_path.append(current_course)
        current_course = graph[current_course]
    ordered_path.append(current_course)
    
    # Step 3: Find the midpoint
    n = len(ordered_path)
    mid_index = (n-1)//2 # Handles both odd and even length correctly

    return ordered_path[mid_index]    

print(find_midpoint_course(all_courses))