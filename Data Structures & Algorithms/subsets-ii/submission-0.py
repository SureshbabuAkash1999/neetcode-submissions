class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.result = []
        nums = sorted(nums)
        self.calculateSubsets(nums=nums, index=0, ans=[])
        return self.result

    def calculateSubsets(self, nums: List[int], index:int, ans:list[int]) -> List[List[int]]:
        if index == len(nums):
            self.result.append(ans[:])
            return
        ans.append(nums[index])
        self.calculateSubsets(nums=nums, index=index+1, ans=ans)
        ans.pop()
        while index<len(nums)-1 and nums[index]==nums[index+1]:
            index+=1
        self.calculateSubsets(nums=nums, index=index+1, ans=ans)