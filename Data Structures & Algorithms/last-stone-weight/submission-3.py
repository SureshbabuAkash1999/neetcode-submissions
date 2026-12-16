import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.heap = stones
        heapq.heapify_max(self.heap)
        while len(self.heap)>1:
            element_1 = heapq.heappop_max(self.heap)
            element_2 = heapq.heappop_max(self.heap)
            diff = abs(element_2-element_1)
            heapq.heappush_max(self.heap, diff)
        return self.heap[0]