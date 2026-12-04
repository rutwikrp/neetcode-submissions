class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        best=0
        while left<right:
            max_h=min(heights[left],heights[right])
            width=right-left
            best=max(best, max_h*width)
            if heights[left]< heights[right]:
                left+=1
            else:
                right-=1
        return best