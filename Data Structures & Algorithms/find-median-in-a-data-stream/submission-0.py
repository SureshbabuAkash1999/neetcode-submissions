import heapq
class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        if not self.left and not self.right:
            self.left.append(num)
            return
        if self.left:
            max_left = self.left[0]
        else:
            max_left = 0
        if num>max_left:
            heapq.heappush(self.right, num)
        else:
            heapq.heappush_max(self.left, num)
        while len(self.left)>len(self.right)+1:
            highest_left = heapq.heappop_max(self.left)
            heapq.heappush(self.right, highest_left)
        while len(self.right)>len(self.left):
            lowest_right = heapq.heappop(self.right)
            heapq.heappush_max(self.left, lowest_right)
    def findMedian(self) -> float:
        if (len(self.left) + len(self.right))%2 == 0:
            return (self.left[0]+self.right[0])/2
        else:
            return self.left[0]