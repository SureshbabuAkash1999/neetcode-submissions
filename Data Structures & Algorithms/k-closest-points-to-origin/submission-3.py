import math
import heapq
class Solution:
    def kClosest(self, points, k):
        self.heap = []
        result = []
        counter = k
        for coordinates in points:
            x, y = coordinates[0], coordinates[1]
            res = math.sqrt((x*x)+(y*y))
            self.heap.append([res,[x,y]])
        heapq.heapify(self.heap)
        while counter!=0:
            val = heapq.heappop(self.heap)
            result.append(val[1])
            counter-=1
        return result
