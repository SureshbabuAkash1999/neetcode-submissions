class Solution:
    def combinationSum(self, nums, target):
        self.result = []
        nums = sorted(nums)
        def dfs(nums, target, index, sum, subset):
            if sum == target:
                self.result.append(subset[:])
                return
            if index>=len(nums):
                return
            if nums[index]>target-sum:
                return
            subset.append(nums[index])
            dfs(nums=nums, target=target, index=index, sum=sum+nums[index], subset=subset)
            subset.pop()
            dfs(nums=nums, target=target, index=index+1, sum=sum, subset=subset)
        dfs(nums=nums, target=target, index=0, sum=0, subset=[])
        return self.result