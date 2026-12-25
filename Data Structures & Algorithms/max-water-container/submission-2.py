class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        max_area = 0 

        L,R = 0, len(heights)-1

        while L < R:

            w = R - L
            
            h = min(heights[L],heights[R])

            a = h * w

            max_area = max(max_area,a)

            if heights[L] < heights[R]:
                L += 1

            else:

                R -= 1

        return max_area