class Solution:
    def subsetsWithDup(self, nums):
        self.result = []
        nums = sorted(nums)
        def dfs(index, subset, nums):
            if index == len(nums):
                self.result.append(subset[:])
                return
            subset.append(nums[index])
            dfs(index=index+1, subset=subset, nums=nums)
            subset.pop()
            while index<len(nums)-1 and nums[index]==nums[index+1]:
                index+=1
            dfs(index=index+1, subset=subset, nums=nums)
        dfs(index=0, subset=[], nums=nums)
        return self.result