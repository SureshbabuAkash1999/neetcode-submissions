import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        self.heap = nums
        heapq.heapify_max(self.heap)
        counter = 0
        while True:
            result = heapq.heappop_max(self.heap)
            counter+=1
            if counter == k:
                break
        return result