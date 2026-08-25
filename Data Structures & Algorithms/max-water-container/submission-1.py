class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L,R = 0, len(heights) - 1

        max_area = 0

        while L < R:

            w = R - L

            h = min(heights[L],heights[R])

            area = w * h

            max_area = max(max_area,area)

            if heights[L] < heights[R]:

                L += 1

            else:
                R -= 1

        return max_area