class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.output = []
        candidates = sorted(candidates)
        self.combinationSumHelper(candidates=candidates, target=target,index=0, sum=0, result=[])
        return self.output
    def combinationSumHelper(self, candidates, target, index, sum, result):
        if sum == target:
            self.output.append(result[:])
            return
        if index>=len(candidates):
            return
        if candidates[index]>target-sum:
            return
        sum+=candidates[index]
        result.append(candidates[index])
        self.combinationSumHelper(candidates=candidates, target=target, index=index+1, sum=sum, result=result)
        result.pop()
        sum-=candidates[index]
        while index<len(candidates)-1 and candidates[index]==candidates[index+1]:
            index+=1
        self.combinationSumHelper(candidates=candidates, target=target, index=index+1, sum=sum, result=result)