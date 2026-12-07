class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        self.output = []
        self.generateParenthesisHelper(n=n, result="", open=0, closed=0)
        return self.output
    def generateParenthesisHelper(self, n: int, result, open, closed):
        if open+closed == 2*n:
            self.output.append(result)
            return
        if open<n:
            self.generateParenthesisHelper(n=n,result=result+"(", open=open+1, closed=closed)
        # result.pop()
        if closed<open:
            self.generateParenthesisHelper(n=n,result=result+")", open=open, closed=closed+1)