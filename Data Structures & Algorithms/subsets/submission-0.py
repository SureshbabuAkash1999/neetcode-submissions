class Solution:
    def __init__(self):
        self.result:list[int] = []
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.subsets_helper(nums=nums, index=0, results=[])
        return self.result
        
    def subsets_helper(self, nums: List[int], index, results:list[int]) -> List[List[int]]:
        if index == len(nums):
            self.result.append(results[:])
            return
        results.append(nums[index])
        self.subsets_helper(nums=nums, index=index+1, results=results)
        results.pop()
        self.subsets_helper(nums=nums, index=index+1, results=results)