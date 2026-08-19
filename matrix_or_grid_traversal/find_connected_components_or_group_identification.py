'''They call it the "Coordinate Mapping" or "Group Identification" problem.

🗺️ The 3rd Grid Variant: Finding Connected Components
Instead of moving a robot from a strict start to an end, this problem asks you to scan the entire grid and find groups of related cells.

The Problem:
You are given a grid of characters or numbers representing a map (for example, a grid of letters representing a word search, or a grid of 0s and 1s where 1 represents land and 0 represents water).

Write a function that counts the total number of distinct "islands" (groups of adjacent 1s connected horizontally or vertically), or returns the coordinates of all cells that can reach a certain area.
'''
'''
They call it the "Coordinate Mapping" or "Group Identification" problem.

🗺️ The 3rd Grid Variant: Finding Connected Components
Instead of moving a robot from a strict start to an end, this problem asks you to scan the entire grid and 
find groups of related cells.

The Problem:
You are given a grid of characters or numbers representing a map (for example, a grid of letters
representing a word search, or a grid of 0s and 1s where 1 represents land and 0 represents water).

Write a function that counts the total number of distinct "islands" (groups of adjacent 1s connected horizontally or vertically), or returns the coordinates of all cells that can reach a certain area.
'''
from collections import deque

def explore_entire_island(grid, start_r, start_c, visited):
    """
    Floods outward from a starting land cell using BFS to find 
    and mark all connected land cells as visited.
    """
    rows, cols = len(grid), len(grid[0])
    queue = deque([(start_r, start_c)])
    visited.add((start_r, start_c))
    
    # 4 Cardinal directions: Up, Down, Left, Right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        r, c = queue.popleft() # Fast O(1) removal from front
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # 1. Boundary check
            if 0 <= nr < rows and 0 <= nc < cols:
                # 2. Land check & 3. Visited check
                if grid[nr][nc] == 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))


def count_islands(grid):
    """
    Scans the global grid and counts total unique connected islands.
    """
    if not grid or not grid[0]:
        return 0
        
    rows, cols = len(grid), len(grid[0])
    visited = set()
    island_count = 0
    
    # Global nested scan across every single cell
    for r in range(rows):
        for c in range(cols):
            # If we find land that hasn't been visited yet, it's a brand new island!
            if grid[r][c] == 1 and (r, c) not in visited:
                island_count += 1
                # Trigger BFS to swallow all connected pieces of this island
                explore_entire_island(grid, r, c, visited)
                
    return island_count


# --- Execution and Testing ---

# Example Grid with 3 distinct islands:
# Island 1: Top-left group of 1s
# Island 2: Lone 1 in the middle right
# Island 3: Pair of 1s in the bottom right corner
sample_grid = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 1, 1]
]

# Run the function
total_islands = count_islands(sample_grid)

print(f"Total number of islands found: {total_islands}")
# Expected Output: Total number of islands found: 3


'''
Notice how the logic stays separated: count_islands handles the discovery of new islands, while explore_entire_island handles the expansion of a single island. Keeping these jobs split into two functions makes your code clean, highly readable, and exceptionally easy to debug while an interviewer watches you type.
'''
