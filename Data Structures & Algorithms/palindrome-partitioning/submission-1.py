class Solution:
    def partition(self, s: str) -> List[List[str]]:
        output = []
        def dfs(result,substring):
            if substring=="":
                output.append(result[:])
                return
            for i in range(len(substring)):
                first_half = substring[0:i+1]
                if palindrome(first_half):
                    result.append(first_half)
                    dfs(result=result, substring=substring[i+1:])
                    result.pop()
        def palindrome(substring):
            reversed_text = substring[::-1]
            if substring == reversed_text:
                return True
            return False
        dfs(result=[], substring=s)
        return output