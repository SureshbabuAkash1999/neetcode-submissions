class Solution:
    def __init__(self):
        self.result = []
    def subsets(self, nums):
        def dfs(nums, index, subset):
            if len(nums) == index:
                self.result.append(subset[:])
                return
            subset.append(nums[index])
            dfs(nums=nums, index=index+1, subset=subset)
            subset.pop()
            dfs(nums=nums, index=index+1, subset=subset)
        dfs(nums=nums, index=0, subset=[])
        return self.result
