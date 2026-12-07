class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        processed = set()
        def dfs(index, r, c):
            if index == len(word):
                return True
            if (r<0 or c<0 or 
                r>=rows or c>=cols or
                word[index]!= board[r][c] or 
                (r,c) in processed):
                return False
            processed.add((r,c))
            res = (
                    dfs(index=index+1, r=r-1, c=c) or
                    dfs(index=index+1, r=r+1, c=c) or
                    dfs(index=index+1, c=c-1, r=r) or
                    dfs(index=index+1, c=c+1, r=r)
            )
            processed.remove((r,c))
            return res
        for r in range(rows):
            for c in range(cols):
                if dfs(index=0, r=r, c=c): return True
        return False