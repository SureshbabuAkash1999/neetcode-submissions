class Solution:
    def pacificAtlantic(self, heights):
        rows, cols = len(heights), len(heights[0])
        pac, atl = set(), set()
        res = []
        def dfs(r,c,seen, height):
            if (r<0 or 
                c<0 or 
                r==rows or 
                c==cols or 
                (r,c) in seen or 
                heights[r][c]<height
                ):
                return
            seen.add((r,c))
            dfs(r+1,c,seen,heights[r][c])
            dfs(r-1,c,seen,heights[r][c])
            dfs(r,c+1,seen,heights[r][c])
            dfs(r,c-1,seen,heights[r][c])
        for c in range(cols):
            dfs(0,c,pac, heights[0][c])
            dfs(rows-1,c,atl, heights[rows-1][c])
        for r in range(rows):
            dfs(r,0,pac, heights[r][0])
            dfs(r,cols-1,atl, heights[r][cols-1])

        for r in range(rows):
            for c in range(cols):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        return res

heights = [[4,2,7,3,4],[7,4,6,4,7],[6,3,5,3,6]]
a = Solution()
print(a.pacificAtlantic(heights=heights))