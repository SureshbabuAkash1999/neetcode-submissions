class Solution:
    def pacificAtlantic(self, heights):
        rows, cols = len(heights), len(heights[0])
        pac, atl = set(), set()
        res = []
        def dfs(r,c,seen,height):
            if (
            (r,c) in seen or 
            r>=rows or 
            c>=cols or 
            r<0 or 
            c<0 or 
            heights[r][c]<height
            ):
                return
            seen.add((r,c))
            dfs(r+1, c, seen, heights[r][c])
            dfs(r-1, c, seen, heights[r][c])
            dfs(r, c+1, seen, heights[r][c])
            dfs(r, c-1, seen, heights[r][c])
        for c in range(cols):
            dfs(r=0, c=c, seen=pac, height=heights[0][c])
            dfs(r=rows-1, c=c, seen=atl, height=heights[rows-1][c])
        for r in range(rows):
            dfs(r=r, c=0, seen=pac, height=heights[r][0])
            dfs(r=r, c=cols-1, seen=atl, height=heights[r][cols-1])

        for r in range(rows):
            for c in range(cols):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        return res