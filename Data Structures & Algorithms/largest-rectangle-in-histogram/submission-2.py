class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        n = len(heights)
        for index,height in enumerate(heights):
            start_index = index
            while stack and height<stack[-1][1]:
                stored_index, stored_height = stack.pop()
                length = index-stored_index
                area = length * stored_height
                max_area = max(area, max_area)
                start_index = stored_index
            stack.append([start_index, height])
        while stack:
            index, height = stack.pop()
            length = n-index
            area = height*length
            max_area = max(area, max_area)
        return max_area

