from collections import deque
class Solution:
    def solve(self,board):
        rows, cols = len(board), len(board[0])
        queue = deque()
        seen = set()
        for r in range(rows):
            if board[r][0] == "O" and (r,0) not in seen:
                board[r][0] = "S"
                queue.append([r,0])
                seen.add((r,0))
        for r in range(rows):
            if board[r][cols-1] == "O" and (r,cols-1) not in seen:
                board[r][cols-1] = "S"
                queue.append([r,cols-1])
                seen.add((r,cols-1))
        for c in range(cols):
            if board[0][c] == "O" and (0,c) not in seen:
                board[0][c] = "S"
                queue.append([0,c])
                seen.add((0,c))
        for c in range(cols):
            if board[rows-1][c] == "O" and (rows-1,c) not in seen:
                board[rows-1][c] = "S"
                queue.append([rows-1,c])
                seen.add((rows-1,c))
        while queue:
            r,c = queue.popleft()
            if not ((r+1,c) in seen or r+1<0 or c<0 or r+1 == rows or c == cols or board[r+1][c] == "X"):
                seen.add((r+1, c))
                board[r+1][c] = "S"
                queue.append([r+1,c])
            if not((r-1,c) in seen or r-1<0 or c<0 or r-1 == rows or c == cols or board[r-1][c] == "X"):
                seen.add((r-1, c))
                board[r-1][c] = "S"
                queue.append([r-1,c])
            if not ((r,c+1) in seen or r<0 or c+1<0 or r == rows or c+1 == cols or board[r][c+1] == "X"):
                seen.add((r, c+1))
                board[r][c+1] = "S"
                queue.append([r,c+1])
            if not ((r,c-1) in seen or r<0 or c-1<0 or r == rows or c-1 == cols or board[r][c-1] == "X"):
                seen.add((r, c-1))
                board[r][c-1] = "S"
                queue.append([r,c-1])
        for r in range(rows):
            for c in range(cols):
                if board[r][c]=="O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"
