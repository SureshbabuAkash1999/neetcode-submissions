class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_count = {}
        for num in nums:
            if num in dict_count:
                return True
            else:
                dict_count[num] = 1
        return False