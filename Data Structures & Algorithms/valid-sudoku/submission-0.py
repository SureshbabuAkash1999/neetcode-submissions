from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)
        for r in range(9):
            for c in range(9):
                value = board[r][c]
                square_value = (r//3, c//3)
                if value == ".":
                    continue
                if value in rows[r] or value in cols[c] or value in squares[square_value]:
                    return False
                rows[r].add(value)
                cols[c].add(value)
                squares[square_value].add(value)
        return True