class Solution:
    def rob(self, nums: List[int]) -> int:
        # rob2 = best money up to the PREVIOUS house
        # rob1 = best money up to TWO houses back
        # both start at 0 because we haven't looked at any house yet
        rob1, rob2 = 0, 0

        # go through the houses one by one, n = money in this house
        for n in nums:
            # option 1: rob this house -> n + best from two back (can't use the neighbor)
            # option 2: skip this house -> keep the best from the previous house
            # max picks the bigger option = best money up to THIS house
            temp = max(n + rob1, rob2)

            # move forward one house:
            rob1 = rob2     # the old "previous" is now "two back"
            rob2 = temp     # the new best is now "previous"

        # after the last house, rob2 is the best total
        return rob2