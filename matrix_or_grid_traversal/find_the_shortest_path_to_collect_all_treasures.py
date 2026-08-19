'''Now, if they say, "You must collect all the treasures on the board, find the minimum steps required," it becomes a much harder problem. This is a mini version of the Traveling Salesperson Problem!

You cannot just use a simple visited = set() of coordinates anymore, because you might need to cross over the same empty space twice to reach a treasure on the other side of the map.

The Strategy: Track "State" (Coordinates + Remaining Treasures)
To solve this, your queue and your visited set must keep track of your current position AND the treasures you have collected so far.

We do this by tracking the remaining treasures as an immutable Python frozenset inside our queue.
'''

from collections import deque

def find_path_for_all_treasures(board, start):
    """
    Finds the minimum steps required to collect ALL treasures (2) on the board.
    """
    if not board or board[start[0]][start[1]] == 1:
        return -1
        
    rows, cols = len(board), len(board[0])
    
    # 1. Scan the board first to find the coordinates of ALL treasures
    all_treasures = set()
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 2:
                all_treasures.add((r, c))
                
    # If there are no treasures on the board, we are already done!
    if not all_treasures:
        return 0
        
    # Queue stores: (row, col, steps, remaining_treasures_frozenset)
    # Using frozenset because it is hashable and can be put into our visited set!
    queue = deque([(start[0], start[1], 0, frozenset(all_treasures))])
    
    # Visited set tracks: (row, col, remaining_treasures)
    visited = {((start[0], start[1]), frozenset(all_treasures))}
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        r, c, steps, remaining = queue.popleft()
        
        # If we step on a treasure that we still need, update our remaining set
        if (r, c) in remaining:
            # Create a new frozenset without the treasure we just picked up
            new_remaining = frozenset(remaining - {(r, c)})
            
            # Base Case: If no treasures are left, we won!
            if not new_remaining:
                return steps
        else:
            new_remaining = remaining
            
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != 1:
                state = ((nr, nc), new_remaining)
                
                # We only skip if we have been to this EXACT cell with this EXACT collection state
                if state not in visited:
                    visited.add(state)
                    queue.append((nr, nc, steps + 1, new_remaining))
                    
    return -1 # Impossible to collect all treasures

# --- Testing Both Scenarios ---
treasure_map = [
    [0, 0, 1, 2],
    [2, 1, 0, 0],
    [0, 0, 0, 2]
]
start_pos = (0, 0)

print(f"Distance to closest treasure: {find_closest_treasure(treasure_map, start_pos)}")
# Expected: 1 (Moves straight down to (1,0) which has a '2')

print(f"Distance to collect ALL treasures: {find_path_for_all_treasures(treasure_map, start_pos)}")
# Expected: 9 (Collects (1,0), loops around the walls to grab the others)