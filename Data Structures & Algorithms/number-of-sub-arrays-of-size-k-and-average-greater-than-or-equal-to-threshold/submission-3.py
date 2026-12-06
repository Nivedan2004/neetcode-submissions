class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0        # how many valid windows we've found
        l = 0          # left edge of the window
        curSum = 0     # sum of the numbers currently in the window

        for r in range(len(arr)):      # r = right edge, moves one step each loop
            curSum += arr[r]           # a new number enters the window on the right

            if r - l + 1 > k:          # window got too big (size is r - l + 1)
                curSum -= arr[l]       # kick out the leftmost number
                l += 1                 # move the left edge forward

            # window is exactly size k AND its average is high enough
            if r - l + 1 == k and curSum / k >= threshold:
                res += 1               # count this window

        return res