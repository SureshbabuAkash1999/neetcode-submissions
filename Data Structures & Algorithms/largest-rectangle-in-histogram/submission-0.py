class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for index, height in enumerate(heights):
            start_index = index

            while stack and height < stack[-1][1]:
                stored_index, stored_height = stack.pop()
                length = index - stored_index
                area = length * stored_height
                max_area = max(area, max_area)
                start_index = stored_index

            stack.append([start_index, height])

        n = len(heights)

        while stack:
            stored_index, stored_height = stack.pop()
            length = n - stored_index
            area = length * stored_height
            max_area = max(area, max_area)

        return max_area