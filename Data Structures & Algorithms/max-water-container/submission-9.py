class Solution:
    def maxArea(self, height: list[int]) -> int:
        res = 0                        # biggest water area found so far
        l, r = 0, len(height) - 1      # left wall at the start, right wall at the end

        while l < r:                   # keep going while there are two different walls
            # width = distance between the walls, depth = the shorter wall
            area = (r - l) * min(height[l], height[r])
            res = max(res, area)       # keep the best area we've seen

            if height[l] < height[r]:  # left wall is shorter
                l += 1                 # move it inward, hoping for a taller wall
            else:                      # right wall is shorter (or equal)
                r -= 1                 # move it inward, hoping for a taller wall

        return res                     # best area after checking all useful pairs