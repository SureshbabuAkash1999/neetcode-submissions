class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers)-1
        while left<right:
            add = numbers[right]+numbers[left]
            if add<target:
                left+=1
            elif add>target:
                right-=1
            else:
                return [left+1, right+1]