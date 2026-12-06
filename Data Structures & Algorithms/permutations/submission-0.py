class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.output = []
        self.used_numbers = {}
        self.permuteHelper(nums=nums, result=[], index=0)
        return self.output
    def permuteHelper(self, nums, result, index):
        if index>=len(nums):
            self.output.append(result[:])
            return
        for num in nums:
            if num not in self.used_numbers:
                result.append(num)
                self.used_numbers[num] = 1
                self.permuteHelper(nums=nums, result=result, index=index+1)
                popped_val = result.pop()
                self.used_numbers.pop(popped_val)