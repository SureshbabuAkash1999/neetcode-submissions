class Solution:
    def partition(self, s):
        self.result = []
        def palindrome(substring):
            if substring == substring[::-1]:
                return True
            else:
                return False
        def dfs(s, substring, output):
            if substring == "":
                self.result.append(output[:])
                return
            for i in range(len(substring)):
                left = substring[0:i+1]
                if palindrome(left):
                    output.append(left)
                    dfs(s=s, substring=substring[i+1:], output=output)
                    output.pop()
        dfs(s=s, substring=s, output=[])
        return self.result