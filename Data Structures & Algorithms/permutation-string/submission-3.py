class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # If s1 is longer than s2, a permutation is impossible
        if len(s1) > len(s2):
            return False

        # Hashmaps to store character frequencies
        countS, countT = {}, {}

        # Count all characters in s1
        # Count only the first window of s2
        for i in range(len(s1)):
            countS[s1[i]] = 1 + countS.get(s1[i], 0)
            countT[s2[i]] = 1 + countT.get(s2[i], 0)

        # Check if the first window itself is a permutation
        if countS == countT:
            return True

        # l points to the character leaving the window
        # r points to the character entering the window
        l, r = 0, len(s1)

        # Keep sliding the window until we reach the end of s2
        while r < len(s2):

            # Decrease the frequency of the outgoing character
            countT[s2[l]] -= 1

            # If its frequency becomes 0, remove it completely
            # This ensures that the hashmap comparison works correctly
            if countT[s2[l]] == 0:
                del countT[s2[l]]

            # Increase the frequency of the incoming character
            countT[s2[r]] = 1 + countT.get(s2[r], 0)

            # If both hashmaps match, we found a permutation
            if countS == countT:
                return True

            # Move both pointers to maintain the same window size
            l += 1
            r += 1

        # No permutation was found in any window
        return False

# Time Complexity - O(n)
# Space Complexity - O(1)