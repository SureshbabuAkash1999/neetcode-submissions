class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.endOfWord = True

    def search(self, word):
        curr = self.root
        def dfs(index, curr):
            if index == len(word):
                return curr.endOfWord

            if word[index] == ".":
                for node in curr.children.values():
                    word_found = dfs(index=index+1, curr=node)
                    if word_found:
                        return word_found
                return False
            if word[index] not in curr.children:
                return False
            return dfs(index=index+1, curr=curr.children[word[index]])
        return dfs(index=0, curr=curr)