class Solution:
    def exist(self, board, word):
        rows, cols = len(board), len(board[0])
        processed = set()
        def dfs(c, r, index):
            if index==len(word):
                return True
            if c<0 or r<0 or c>=cols or r>=rows or (r,c) in processed or board[r][c]!=word[index]:
                return False
            processed.add((r,c))
            if (
            dfs(c=c, r=r+1, index=index+1) or 
            dfs(c=c, r=r-1, index=index+1) or
            dfs(c=c+1, r=r, index=index+1) or
            dfs(c=c-1, r=r, index=index+1)
            ):
                return True
            processed.remove((r,c))
        for r in range(rows):
            for c in range(cols):
                if dfs(r=r, c=c, index=0):
                    return True
        return False
