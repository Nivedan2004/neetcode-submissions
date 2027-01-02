# Boyer - Moore Voting Algorithm 

class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        # Stores our current candidate for the majority element
        res = 0

        # Stores the remaining votes after cancellation
        count = 0

        # Go through every number in the array
        for n in nums:

            # If all previous votes have been cancelled,
            # choose the current number as our new candidate
            if count == 0:
                res = n

            # If the current number matches our candidate,
            # increase its vote count by 1
            if n == res:
                count += 1

            # If the current number is different,
            # cancel one vote from our candidate
            else:
                count -= 1

        # The majority element appears more than half the time,
        # so it cannot be completely cancelled by other numbers.
        # Return the final candidate
        return res

# Time Complexity: O(n) - We traverse the array once.
# Space Complexity: O(1) - We only use two extra variables.