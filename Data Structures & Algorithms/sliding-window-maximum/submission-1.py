class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        # Store the maximum element of each window
        res = []

        # Store indices of potential maximum elements
        # Their values are maintained in decreasing order
        q = deque()

        # Initialize the left and right pointers
        l = r = 0

        while r < len(nums):

            # Remove smaller elements from the back of the queue
            # They cannot become the maximum while nums[r] is in the window
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            # Add the index of the current element
            q.append(r)

            # Remove the first index if it is outside the current window
            if l > q[0]:
                q.popleft()

            # Check if the window has reached the required size k
            if (r - l + 1) == k:

                # The first index in the queue points to the maximum
                res.append(nums[q[0]])

                # Move the left pointer to shift the window
                l += 1

            # Move the right pointer to process the next element
            r += 1

        # Return the maximum elements of all windows
        return res

# Time Complexity: O(n)
# Each index is added once and removed at most once.

# Space Complexity: O(k)
# The deque requires space proportional to the window size,
# excluding the result list.