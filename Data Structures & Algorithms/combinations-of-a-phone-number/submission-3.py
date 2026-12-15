class Solution:
    def letterCombinations(self, digits: str):
        self.result = []
        lookup = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }
        def dfs(substring, index):
            if len(substring) == len(digits):
                self.result.append(substring)
                return
            for c in lookup[digits[index]]:
                dfs(substring=substring+c, index=index+1)
        if digits:
            dfs(substring="", index=0)
        return self.result