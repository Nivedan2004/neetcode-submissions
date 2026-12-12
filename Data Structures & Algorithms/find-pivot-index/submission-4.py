class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)                  # sum of the whole array, computed once: O(n)

        leftSum = 0                        # sum of everything to the left of index i (starts empty)
        for i in range(len(nums)):         # try every index as the possible pivot
            # everything that isn't the left part or the pivot itself must be the right part
            rightSum = total - nums[i] - leftSum

            if leftSum == rightSum:        # both sides equal, so i is the pivot
                return i                   # the first (leftmost) pivot is what the problem wants

            leftSum += nums[i]             # move on: the current number now joins the left side

        return -1                          # no index balanced both sides