If you see a grid problem, mentally run through this 4-step checklist:

Identify the goal: Is it any path (DFS), the shortest path (BFS with deque), or group counting (Double for-loop + traversal)?

Setup your structures immediately: Write your directions = [(-1,0), (1,0), (0,-1), (0,1)] and visited = set() right away.

Write boundary checks defensively: 0 <= nr < rows and 0 <= nc < cols.

Be careful with dimensions: Always remember that rows = len(grid) and cols = len(grid[0]). Mixing up rows and columns is the number one cause of IndexError during live coding.