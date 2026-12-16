import heapq
class Solution:
    def findKthLargest(self, nums, k):
        max_heap = nums
        heapq.heapify_max(max_heap)
        counter = k-1
        while True:
            res = heapq.heappop_max(max_heap)
            if counter==0:
                return res
            counter-=1