class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        maxarea = 0

        heights.append(0)

        for r in range(len(heights)):

            while stack and heights[stack[-1]] > heights[r]:

                h = heights[stack.pop()]

                if stack:
                    w = r - stack[-1] - 1
                else:
                    w = r

                area = h * w
                maxarea = max(maxarea, area)

            stack.append(r)

        return maxarea