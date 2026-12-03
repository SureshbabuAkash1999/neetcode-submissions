class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1
        min_value = float("inf")
        while left<=right:
            mid = (left+right)//2
            if nums[mid]<=nums[right]:
                min_value = min(nums[mid], min_value)
                right = mid-1
            else:
                min_value = min(nums[left], min_value)
                left = mid+1
        return min_value