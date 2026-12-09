class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class Solution:
    def __init__(self):
        self.root = TrieNode()
    def add_nodes(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        processed = set()
        result = set()
        for word in words:
            self.add_nodes(word)
        def dfs(r, c, node, word):
            if node.endOfWord:
                result.add(word)
            if r<0 or c<0 or r>=rows or c>=cols or board[r][c] not in node.children or (r,c) in processed:
                return False
            processed.add((r,c))
            res = (
                   dfs(r=r-1, c=c, node=node.children[board[r][c]], word=word+board[r][c]) or
                   dfs(r=r+1, c=c, node=node.children[board[r][c]], word=word+board[r][c]) or
                   dfs(r=r, c=c-1, node=node.children[board[r][c]], word=word+board[r][c]) or
                   dfs(r=r, c=c+1, node=node.children[board[r][c]], word=word+board[r][c])
                   )
            processed.remove((r,c))
            return res
        curr = self.root
        for r in range(rows):
            for c in range(cols):
                dfs(r=r, c=c, node=curr, word="")
                if len(result) == len(words):
                    return list(result)
        return list(result)