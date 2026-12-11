import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        self.heap = []
        result = []
        for x, y in points:
            dist = pow(x,2)+pow(y,2)
            self.heap.append([dist, [x, y]])
        heapq.heapify(self.heap)
        while k>0:
            val = heapq.heappop(self.heap)
            result.append(val[1])
            k-=1
        return result