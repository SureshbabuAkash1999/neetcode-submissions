class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        left = 0
        right = (rows*cols)-1
        while left<=right:
            mid = (left+right)//2
            if target == matrix[mid//cols][mid%cols]:
                return True
            elif target>matrix[mid//cols][mid%cols]:
                left = mid+1
            else:
                right = mid-1
        return False