class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', '}': '{', ']': '['}
        for i in s:
            if i in pairs:
                if not stack or pairs[i]!=stack.pop():
                    return False
            else:
                stack.append(i)
        if len(stack) == 0:
            return True
        else:
            return False