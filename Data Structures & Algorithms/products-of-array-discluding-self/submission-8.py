class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * (len(nums))          # answer array, starts as all 1s

        # PASS 1: left to right
        prefix = 1                       # product of everything to the LEFT of i (nothing yet, so 1)
        for i in range(len(nums)):
            res[i] = prefix              # store the product of all numbers left of i
            prefix *= nums[i]            # now include nums[i], so the next index sees it on its left

        # PASS 2: right to left
        postfix = 1                      # product of everything to the RIGHT of i (nothing yet, so 1)
        for i in range(len(nums) - 1, -1, -1):   # start at the last index, go down to 0
            res[i] *= postfix            # multiply in the product of all numbers right of i
            postfix *= nums[i]           # now include nums[i], so the next index (to its left) sees it

        return res                       # each spot = (product on left) x (product on right)