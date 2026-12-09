class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True
    
    def search(self, word: str) -> bool:
        curr = self.root
        def dfs(node, index=0):
            if index == len(word):
                return node.endOfWord
            if word[index] == ".":
                for child in node.children.values():
                    search = dfs(node=child, index=index+1)
                    if search:
                        return True
                return False
            if word[index] not in node.children:
                return False
            return dfs(node=node.children[word[index]], index=index+1)
        return dfs(node=curr)