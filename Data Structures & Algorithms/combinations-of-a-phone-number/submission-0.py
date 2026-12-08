class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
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
        output = []
        def backtracking(substring, i):
            if len(substring) == len(digits):
                output.append(substring)
                return
            for c in lookup[digits[i]]:
                backtracking(substring=substring+c, i=i+1)
        if digits:
            backtracking(substring="", i=0)
        return output
