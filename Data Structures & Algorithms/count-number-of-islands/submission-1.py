class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        rows = len(grid)
        cols = len(grid[0])
        counter=0
        def dfs(row, col):
            if row<0 or col<0 or row>=rows or col>=cols or (row, col) in seen:
                return
            if int(grid[row][col]) == 0:
                return
            if int(grid[row][col]) == 1:
                pass
            seen.add((row, col))
            dfs(row=row-1, col=col)
            dfs(row=row+1, col=col)
            dfs(row=row, col=col-1)
            dfs(row=row, col=col+1)
        for row in range(rows):
            for col in range(cols):
                if (row,col) not in seen and int(grid[row][col]) == 1:
                    dfs(row, col)
                    counter+=1
        return counter