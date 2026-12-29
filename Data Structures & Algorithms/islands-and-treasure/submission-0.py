from collections import deque
class Solution:
    def islandsAndTreasure(self, grid):
        queue = deque()
        rows, cols = len(grid), len(grid[0])
        seen = set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append([r,c])
        def bfs(r,c):
            while queue:
                r,c = queue.popleft()
                if not(r+1>=rows or c>=cols or (r+1,c) in seen or r+1<0 or c<0):
                    if grid[r+1][c] > 1:
                        grid[r+1][c]= grid[r][c] + 1
                        queue.append([r+1,c])
                        seen.add((r+1,c))
                    # elif grid[r+1][c] !=0:
                    #     grid[r+1][c]=grid[r][c]+1
                    #     queue.append([r+1,c])
                if not(r-1>=rows or c>=cols or (r-1,c) in seen or r-1<0 or c<0):  
                    if grid[r-1][c] > 1:
                        grid[r-1][c] = grid[r][c]+ 1
                        queue.append([r-1,c])
                        seen.add((r-1,c))
                    # elif grid[r-1][c] !=0:
                    #     grid[r-1][c]=grid[r][c]+1
                    #     queue.append([r-1,c])
                if not(r>=rows or c-1>=cols or (r,c-1) in seen or r<0 or c-1<0):
                    if grid[r][c-1]>1:
                        grid[r][c-1] = grid[r][c] + 1
                        queue.append([r,c-1])
                        seen.add((r,c-1))
                    # elif grid[r][c-1] !=0:
                    #     grid[r][c-1]=grid[r][c]+1
                    #     queue.append([r,c-1])
                if not(r>=rows or c+1>=cols or (r,c+1) in seen or r<0 or c+1<0): 
                    if grid[r][c+1] > 1:
                        grid[r][c+1] = grid[r][c]+ 1
                        queue.append([r,c+1])
                        seen.add((r,c+1))
                    # elif grid[r][c+1] !=0:
                    #     grid[r][c+1]=grid[r][c]+1
                    #     queue.append([r,c+1])
        bfs(r,c)

# Input: [
#   [2147483647,-1,0,2147483647],
#   [2147483647,2147483647,2147483647,-1],
#   [2147483647,-1,2147483647,-1],
#   [0,-1,2147483647,2147483647]
# ]