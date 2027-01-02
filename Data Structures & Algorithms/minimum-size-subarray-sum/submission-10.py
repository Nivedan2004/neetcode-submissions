class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        # Initialize the left pointer and current window sum
        l = total = 0

        # Initialize the minimum length to infinity
        # because we haven't found a valid subarray yet
        res = float("inf")

        # Move the right pointer through the array
        for r in range(len(nums)):

            # Add the current number to the window sum
            total += nums[r]

            # Keep shrinking the window as long as
            # the sum is greater than or equal to target
            while total >= target:

                # Calculate the current window length
                # and save the smallest length found so far
                res = min(r - l + 1, res)

                # Remove the leftmost number from the sum
                total -= nums[l]

                # Move the left pointer forward
                l += 1

        # If res is still infinity, no valid subarray exists
        # Otherwise, return the smallest length found
        return 0 if res == float("inf") else res

# Time Complexity: O(n)
# Both pointers move through the array at most once.

# Space Complexity: O(1)
# We only use a few extra variables.