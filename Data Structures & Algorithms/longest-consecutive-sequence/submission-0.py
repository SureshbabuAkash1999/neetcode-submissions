class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count = 0
        temp = 0
        freq = {}
        for value in nums:
            if value not in freq:
                freq[value] = 1
            else:
                freq[value]+=1
        for value in nums:
            if value-1 not in freq:
                temp = value+1
                count = 1
                while temp in freq:
                    count+=1
                    temp+=1
                max_count = max(count, max_count)
        return max_count