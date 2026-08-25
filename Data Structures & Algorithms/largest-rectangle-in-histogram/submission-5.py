class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        stack = []

        maxArea = 0

        for i,h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index,barheight=stack.pop()
                maxArea = max(maxArea,barheight * (i - index))
                start = index
            stack.append((start,h))


        for index,height in stack:

            maxArea = max(maxArea, height * (len(heights) - index))

        return maxArea