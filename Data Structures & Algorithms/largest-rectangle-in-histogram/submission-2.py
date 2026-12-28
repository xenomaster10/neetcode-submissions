class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        n = len(heights)
        for i in range(n):
            if not stack or stack[-1][1] <= heights[i]:
                stack.append([i, heights[i]])
            else:
                while stack and stack[-1][1] > heights[i]:
                    index = stack.pop()[0]
                    stack.append([index, heights[i]])
                    max_area = max(max_area, (i - index)*heights[i])
        for el in stack:
            max_area = max(max_area, (n - el[0])*el[1])
        return max_area