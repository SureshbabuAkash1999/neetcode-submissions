class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count = {}
        freq = []
        result = []
        for num in nums:
            if num not in num_count:
                num_count[num] = 1
            else:
                num_count[num]+=1
        freq = [[]for _ in range(len(nums)+1)]
        for value, count in num_count.items():
            freq[count].append(value)
        for n in range(len(freq)-1, -1, -1):
            for val in freq[n]:
                result.append(val)
                if len(result)==k:
                    return result