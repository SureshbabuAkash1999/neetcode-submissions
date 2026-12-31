from collections import deque
class Solution:
    def orangesRotting(self, grid):
        rows, cols = len(grid), len(grid[0])
        counter = 0
        queue = deque()
        seen = set()
        length = 0
        rotten = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append([r, c])
        while queue:
            if length == 0:
                length = len(queue)
                rotten = False
            r, c = queue.popleft()
            if not(r+1>=rows or c>=cols or r+1<0 or c<0 or (r+1,c) in seen) and grid[r+1][c] == 1:
                grid[r+1][c]+=1
                queue.append([r+1,c])
                seen.add((r+1,c))
                rotten = True
            if not(r-1>=rows or c>=cols or r-1<0 or c<0 or (r-1,c) in seen) and grid[r-1][c] == 1:
                grid[r-1][c]+=1
                queue.append([r-1,c])
                seen.add((r-1,c))
                rotten = True
            if not(r>=rows or c+1>=cols or r<0 or c+1<0 or (r,c+1) in seen) and grid[r][c+1] == 1:
                grid[r][c+1]+=1
                queue.append([r,c+1])
                seen.add((r,c+1))
                rotten = True
            if not(r>=rows or c-1>=cols or r<0 or c-1<0 or (r,c-1) in seen) and grid[r][c-1] == 1:
                grid[r][c-1]+=1
                queue.append([r,c-1])
                seen.add((r,c-1))
                rotten = True
            length-=1                
            if length == 0 and rotten==True:
                counter+=1
                rotten = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1
        return counter      
# grid = [[1,1,0],[0,1,1],[0,1,2]]