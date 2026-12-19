import heapq
class MedianFinder:
    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        if not self.left and not self.right:
            self.left.append(num)
            return
        if self.left[0]>num:
            heapq.heappush_max(self.left, num)
        else:
            heapq.heappush(self.right, num)
        while len(self.right)>len(self.left):
            val = heapq.heappop(self.right)
            heapq.heappush_max(self.left,val)
        while len(self.left)>len(self.right)+1:
            val = heapq.heappop_max(self.left)
            heapq.heappush(self.right,val)

    def findMedian(self) -> float:
        if (len(self.left)+len(self.right))%2 == 0:
            median = (self.left[0]+self.right[0])/2
            return median
        else:
            return self.left[0]