class Solution:
    def total_eating_hours(self, piles: List[int], k: int) -> int:
        total_hours = 0
        for pile in piles:
            quotient = pile//k
            remainder = pile%k
            if remainder!=0:
                hours_required = quotient+1
            else:
                hours_required = quotient
            total_hours+=hours_required
        return total_hours

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        answer = max(piles)
        right = max(piles)
        while left<=right:
            mid = (left+right)//2
            total_hours = self.total_eating_hours(piles, k=mid)
            if total_hours <=h:
                answer = min(answer, mid)
                right = mid-1
            else:
                left = mid+1
        return answer