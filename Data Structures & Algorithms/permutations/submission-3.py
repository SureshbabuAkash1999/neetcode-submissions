class Solution:
    def permute(self, nums):
        self.result = []
        self.used_numbers = {}
        def dfs(nums, subset):
            if len(subset) == len(nums):
                self.result.append(subset[:])
                return
            for num in nums:
                if num not in self.used_numbers:
                    subset.append(num)
                    self.used_numbers[num]=1
                    dfs(nums=nums, subset=subset)
                    subset.pop()
                    self.used_numbers.pop(num)
        dfs(nums=nums, subset=[])
        return self.result