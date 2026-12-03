class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_nums = {}
        for index, num in enumerate(nums):
            difference = target-num
            if difference in dict_nums:
                return [dict_nums[difference], index]
            else:
                dict_nums[num] = index
