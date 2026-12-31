class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        res = 0  # Number of valid subarrays

        curSum = 0  # Running sum

        prefixSums = {0: 1}  # Previous sums and their counts

        for n in nums:

            # Add the current number
            curSum += n

            # Calculate how much we need to remove
            diff = curSum - k

            # Count valid subarrays ending here
            res += prefixSums.get(diff, 0)

            # Remember the current sum
            prefixSums[curSum] = 1 + prefixSums.get(curSum, 0)

        return res