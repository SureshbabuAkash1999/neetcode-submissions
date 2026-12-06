class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.output=[]
        nums = sorted(nums)
        self.combinationsHelper(nums=nums, sum=0, index=0, target=target, result=[])
        return self.output
    def combinationsHelper(self, nums, sum, index, target, result):
        if sum == target:
            self.output.append(result[:])
            return
        if index>=len(nums):
            return
        if nums[index]>target-sum:
            return
        sum+=nums[index]
        result.append(nums[index])
        self.combinationsHelper(nums=nums, sum=sum, index=index, target=target, result=result)
        result.pop()
        sum-=nums[index]
        self.combinationsHelper(nums=nums, sum=sum, index=index+1, target=target, result=result)