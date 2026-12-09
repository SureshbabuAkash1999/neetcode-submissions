class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        negativeDiagonal = set() #c-r
        positiveDiagonal = set() #c+r
        result = []
        board = [["."]*n for i in range(n)]
        def backtracking(r):
            if r == n:
                copy = ["".join(row) for row in board]
                result.append(copy)
                return
            for c in range(n):
                if c in cols or c-r in negativeDiagonal or c+r in positiveDiagonal:
                    continue
                board[r][c] = "Q"
                cols.add(c)
                negativeDiagonal.add(c-r)
                positiveDiagonal.add(c+r)
                backtracking(r+1)
                board[r][c] = "."
                cols.remove(c)
                negativeDiagonal.remove(c-r)
                positiveDiagonal.remove(c+r)
        backtracking(0)
        return result