class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur=self.root
        for c in word:
            if c not in cur.children:
                cur.children[c]=TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True
    
    def search(self, word: str) -> bool:
        self.word = word
        value_found = self.search_helper(node=self.root)
        return value_found
    def search_helper(self, node, index=0):
        if index == len(self.word):
            return node.endOfWord
        if self.word[index] == ".":
            for child in node.children.values():
                search = self.search_helper(node=child, index=index+1)
                if search:
                    return True
            return False
        if self.word[index] not in node.children:
            return False
        return self.search_helper(node=node.children[self.word[index]], index=index+1)
