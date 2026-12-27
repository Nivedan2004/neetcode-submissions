class Solution:
    def findMin(self, nums: List[int]) -> int:

        l = 0
        r = len(nums) - 1

        # Keep searching until both pointers meet
        while l < r:
            m = (l + r) // 2

            # If the middle value is greater than the rightmost value,
            # the minimum must be somewhere to the right of mid
            if nums[m] > nums[r]:
                l = m + 1

            # Otherwise, the minimum is either at mid or to its left
            else:
                # Keep mid because it could itself be the minimum
                r = m

        # Both pointers now point to the minimum element
        return nums[l]