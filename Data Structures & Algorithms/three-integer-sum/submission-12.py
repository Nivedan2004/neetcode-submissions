class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # Store all valid triplets in this list
        res = []

        # Sort the array so that moving left or right
        # helps us increase or decrease the sum
        nums.sort()

        # i is the index and a is the value at that index
        # Keep a fixed and find the other two numbers
        for i, a in enumerate(nums):

            # If we have already used this value as our
            # first number, skip it to avoid duplicate triplets
            if i > 0 and a == nums[i - 1]:
                continue

            # Left pointer starts immediately after i
            # Right pointer starts at the end of the array
            l, r = i + 1, len(nums) - 1

            # Keep searching until the two pointers meet
            while l < r:

                # Add the three numbers
                threeSum = a + nums[l] + nums[r]

                # If the sum is greater than 0,
                # we need a smaller number
                # So move the right pointer to the left
                if threeSum > 0:
                    r -= 1

                # If the sum is less than 0,
                # we need a bigger number
                # So move the left pointer to the right
                elif threeSum < 0:
                    l += 1

                # If the sum is exactly 0,
                # we have found a valid triplet
                else:
                    res.append([a, nums[l], nums[r]])

                    # Move left pointer to find another triplet
                    l += 1

                    # Skip repeated values at the left pointer
                    # so we don't store the same triplet again
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

        # Return all unique triplets that add up to 0
        return res