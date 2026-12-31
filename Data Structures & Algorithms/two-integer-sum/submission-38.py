class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # Store each number and its index
        hashMap = {}

        for i, n in enumerate(nums):

            # Find the number needed to reach the target
            diff = target - n

            # If the required number already exists,
            # return the indices of both numbers
            if diff in hashMap:
                return [hashMap[diff], i]

            # Otherwise, store the current number and its index
            hashMap[n] = i

# Time Complexity: O(n) - Traverse the array once.
# Space Complexity: O(n) - Store numbers and indices.