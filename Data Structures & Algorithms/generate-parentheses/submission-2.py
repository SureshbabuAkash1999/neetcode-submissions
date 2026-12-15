class Solution:
        def generateParenthesis(self, n):
            self.result = []
            def dfs(n, subset, opened, closed):
                if opened+closed == 2*n:
                    self.result.append(subset)
                    return
                if opened<n:
                     dfs(n=n, subset=subset+"(",opened=opened+1, closed=closed)
                if closed<opened:
                     dfs(n=n, subset=subset+")",opened=opened, closed=closed+1)
            dfs(n=n,subset="",opened=0,closed=0)
            return self.result