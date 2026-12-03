from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0
        temp_deque = deque()
        max_values = []
        for right in range(len(nums)):
            while temp_deque and nums[temp_deque[-1]]<nums[right]:
                temp_deque.pop()            
            temp_deque.append(right)
            while temp_deque and temp_deque[0]<left:
                temp_deque.popleft()

            if (right-left+1)>=k:
                max_values.append(nums[temp_deque[0]])
                left+=1 
        return max_values         