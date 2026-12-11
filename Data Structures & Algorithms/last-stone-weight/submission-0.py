import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.heap = stones
        heapq.heapify_max(self.heap)
        while len(self.heap)>1:
            stone1 = heapq.heappop_max(self.heap)
            stone2 = heapq.heappop_max(self.heap)
            diff = abs(stone1-stone2)
            heapq.heappush_max(self.heap, diff)
        if not self.heap:
            return 0
        else:
            return self.heap[0]