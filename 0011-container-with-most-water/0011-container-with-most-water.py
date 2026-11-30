class Solution:
    def maxArea(self, height: list[int]) -> int:
        l,r=0,len(height)-1
        max_w=0
        while l<r:
            a=(r-l)*(min(height[l],height[r]))
            max_w=max(max_w,a)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return max_w