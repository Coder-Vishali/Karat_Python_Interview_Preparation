'''
Scenario 1: Find the Distance to the Closest Treasure
If the interviewer says, "There are multiple treasures (2s) on the board, find the shortest distance to any single treasure," this is a straightforward modification of your BFS template.

Because BFS expands outward like a ripple in water, the very first time your queue pulls a coordinate that is a 2, you are guaranteed to have found the closest one. You can immediately return the steps.
'''

from collections import deque

def find_closest_treasure(board, start):
    """
    Finds the shortest distance from a start coordinate to the CLOSEST treasure (2).
    0 = Empty path, 1 = Wall, 2 = Treasure
    """
    if not board or board[start[0]][start[1]] == 1:
        return -1
        
    rows, cols = len(board), len(board[0])
    queue = deque([(start[0], start[1], 0)]) # (row, col, steps)
    visited = {(start[0], start[1])}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        r, c, steps = queue.popleft()
        
        # Base Case: The moment we land on ANY treasure, return the steps!
        if board[r][c] == 2:
            return steps
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols:
                # Can walk on empty spaces (0) or treasures (2), but not walls (1)
                if board[nr][nc] != 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps + 1))
                    
    return -1 # No treasure is reachable