'''
Question 1: Matrix Traversal (Highly Likely)

The Problem: Find Rectangles of Zeros
Prompt: You are given a 2D binary board containing only 1s (representing land) and 0s (representing water). 
The water forms closed rectangular shapes. 
Find the coordinates (top-left and bottom-right corners) of all rectangular zero-island

'''

board = [
  [1, 1, 1, 1, 1, 1],
  [1, 0, 0, 1, 1, 1],
  [1, 0, 0, 1, 1, 1],
  [1, 1, 1, 1, 0, 0],
  [1, 1, 1, 1, 0, 0]
]
# Expected Output: [ [[1, 1], [2, 2]], [[3, 4], [4, 5]] ]


def find_rectangles(board):
    rows = len(board)
    cols = len(board[0])
    print(rows)
    print(cols)
    rectangles = []
    for r in range(rows):
      for c in range(cols):
        if board[r][c]==0:
          # We found the top left corner
          top_left = [r,c]
          
          #Figure out the width
          width = 0
          # Gradually increase the width to check for 0 in the same rows
          # and thereby increasing the width
          while c+width <cols and board[r][c+width]==0:
            width+=1
            
          # Figure out the height
          height=0
          while r+height < rows and board[r+height][c]==0:
            height+=1
            
          bottom_right = [r+height-1,c+width-1]
          rectangles.append([top_left, bottom_right])
          
          #Sink or clear this rectangle so we don't count it again
          for i in range(r,r+height):
            for j in range(c, c+width):
              board[i][j]=1 # We are marking it as visited
              
    return rectangles
            
    
    
rectangles = find_rectangles(board)
print(rectangles)