class Solution:
    def binary_search(self, nums:list[int], target) -> int:
        left = 0
        right = len(nums)-1
        while left<=right:
            mid = (left+right)//2
            if target == nums[mid]:
                return target
            elif nums[mid]<target:
                left = mid+1
            else:
                right = mid-1
        return -1

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        flattened = []
        for row in range(len(matrix)):
            for column in range(len(matrix[0])):
                flattened.append(matrix[row][column])
        search_status = self.binary_search(nums=flattened, target = target)
        if search_status!=-1:
            return True
        else:
            return False