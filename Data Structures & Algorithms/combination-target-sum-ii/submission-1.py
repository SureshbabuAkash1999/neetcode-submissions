class Solution:
        def combinationSum2(self, candidates, target):
                self.result = []
                candidates = sorted(candidates)
                def dfs(candidates, target, sum, index, subset):
                        if target==sum:
                                self.result.append(subset[:])
                                return
                        if index>=len(candidates):
                                return
                        if candidates[index]+sum>target:
                                return
                        subset.append(candidates[index])
                        dfs(candidates=candidates, target=target, sum=sum+candidates[index], index=index+1, subset=subset)
                        subset.pop()
                        while index<len(candidates)-1 and candidates[index]==candidates[index+1]:
                                index+=1
                        dfs(candidates=candidates, target=target, sum=sum, index=index+1, subset=subset)
                dfs(candidates=candidates, target=target, sum=0, index=0, subset=[])
                return self.result