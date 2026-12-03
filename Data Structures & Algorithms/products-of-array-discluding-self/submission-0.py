class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output =[]
        n = len(nums)
        pre = 1
        post = 1
        i = 0
        output = []
        for num in nums:
            output.append(pre)
            pre*=num
        for i in range(len(nums)-1, -1, -1):
            temp = output[i]
            output[i] = temp*post
            post*=nums[i]
        return output