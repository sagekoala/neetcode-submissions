class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        L, R = 0, len(heights) - 1
        while L < R:
            curr_w = R - L
            curr_h = min(heights[L], heights[R])
            max_area = max(max_area, curr_w * curr_h)
            if heights[L] < heights[R]: L += 1
            else: R -= 1
        return max_area