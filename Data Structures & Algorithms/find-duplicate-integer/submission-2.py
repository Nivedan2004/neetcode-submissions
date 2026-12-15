class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        # Start both pointers at index 0
        slow, fast = 0, 0

        # PART 1: Find a meeting point inside the cycle
        while True:

            # Move slow one step
            # The current value tells us the next index
            slow = nums[slow]

            # Move fast two steps
            fast = nums[nums[fast]]

            # If both pointers meet, stop this loop
            if slow == fast:
                break

        # PART 2: Find where the cycle begins

        # Create another slow pointer at the beginning
        # Keep the original slow at the meeting point
        slow2 = 0

        while True:

            # Move both pointers one step at a time
            slow = nums[slow]
            slow2 = nums[slow2]

            # They will meet at the cycle entrance
            # The entrance is our duplicate number
            if slow == slow2:
                return slow