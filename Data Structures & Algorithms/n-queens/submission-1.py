class Solution:
    def solveNQueens(self, n):
        self.result = []
        board = [["."]*n for _ in range(n)]
        neg_diag = set()
        pos_diag = set()
        cols = set()
        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                self.result.append(copy)
                return
            for c in range(n):
                if c in cols or r-c in neg_diag or c+r in pos_diag:
                    continue
                board[r][c] = "Q"
                cols.add(c)
                pos_diag.add(c+r)
                neg_diag.add(r-c)
                dfs(r=r+1)
                board[r][c] = "."
                cols.remove(c)
                pos_diag.remove(c+r)
                neg_diag.remove(r-c)
        dfs(r=0)
        return self.result
