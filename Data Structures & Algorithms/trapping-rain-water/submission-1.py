class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:                          # no bars, no water
            return 0

        l, r = 0, len(height) - 1               # left pointer at the start, right pointer at the end
        leftMax, rightMax = height[l], height[r]  # tallest wall seen so far from each side
        res = 0                                 # total water trapped

        while l < r:                            # keep going until the pointers meet
            if leftMax < rightMax:              # left side is the shorter wall, so it decides the water level
                l += 1                          # step the left pointer inward
                leftMax = max(leftMax, height[l])   # update the tallest wall on the left
                res += leftMax - height[l]      # water on this bar = tallest wall - bar height
            else:                               # right side is the shorter (or equal) wall
                r -= 1                          # step the right pointer inward
                rightMax = max(rightMax, height[r]) # update the tallest wall on the right
                res += rightMax - height[r]     # water on this bar = tallest wall - bar height

        return res                              # total water after visiting every bar


        