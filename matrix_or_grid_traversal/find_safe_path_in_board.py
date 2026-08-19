'''
Finding a Path in a Board with Obstacles.

The Problem:
You are given a 2D board where:

0 represents an empty space you can walk through.

1 represents a wall / obstacle you cannot walk through.

You are also given a start coordinate (r1, c1) and an end coordinate (r2, c2). Write a function that returns True if there is a valid path from start to end, and False if it is completely blocked.

'''

board = [
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [1, 1, 0, 0]
]
start = (0, 0)
end = (2, 2)

'''
DFS is an excellent choice here because it is simple to implement recursively and uses less memory than 
BFS when you just need to find any valid path.

"Now, find the shortest path from the start to the end, and return the minimum number of steps."

This is where your choice of algorithm matters:

DFS is great for finding any path, but it is terrible for finding the shortest path because
it explores deeply down one wrong branch before checking shorter ones.

BFS (Breadth-First Search) is the golden standard for shortest paths in an unweighted grid.

Because it explores outward in even "waves" (level by level), the very first time it touches the end coordinate, 
you are guaranteed to have found the absolute shortest path.

'''

'''
To track the shortest path steps cleanly using BFS, we use a queue and store the distance right 
along with the coordinates as a tuple: (row, col, distance)
'''


from collections import deque

board = [
    [0, 0, 1, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [1, 1, 0, 0]
]
start = (0, 0)
end = (2, 2)

def find_shortest_path(board, start, end):
    # Edge case check - whether the board is empty or  start point is obstacle or end point is obstacle
    if not board or board[start[0]][start[1]] == 1 or board[end[0]][end[1]] == 1:
        return -1


    # Get the board rows and cols
    rows, cols = len(board), len(board[0])
    # Assign the queue with the start point in the board
    # Add the start point and distance to queue
    queue = deque([(start[0], start[1], 0)]) # (row, col, steps)
    # Add the start point to visited node
    visited = {(start[0], start[1])} # Track visited tuples or path
    
    # Create a directions array
    # up, down, left, right
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    
    while queue:
        r,c, steps = queue.popleft()
        
        # Base case: we reached the target!
        if (r,c) == end:
            return steps
        
        # Explore all 4 neighbors
        for dr, dc in directions:
            nr,nc = r + dr, c + dc
            
            # 1. Boundary check & 2. Obstacle check & 3. Visited check
            if 0<= nr < rows and 0<=nc <cols and board[nr][nc]==0 and (nr,nc) not in visited:
                visited.add((nr,nc))
                queue.append((nr,nc,steps+1))
                
        
    return -1 # no path found

print(find_shortest_path(board, start, end))