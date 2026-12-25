class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        max_counter = 0
        def dfs(col, row, counter=0):
            if row<0 or col<0 or row>=rows or col>=cols or (row,col) in seen:
                return counter
            if grid[row][col] == 0:
                return counter
            if grid[row][col] == 1:
                counter+=1
            seen.add((row,col))
            counter = dfs(col=col, row=row+1, counter=counter)
            counter = dfs(col=col, row=row-1, counter=counter)
            counter = dfs(col=col+1, row=row, counter=counter)
            counter = dfs(col=col-1, row=row, counter=counter)
            return counter
        for row in range(rows):
            for col in range(cols):
                if (row, col) not in seen and grid[row][col] == 1:
                    max_counter = max(dfs(row=row,col=col), max_counter)
        return max_counter