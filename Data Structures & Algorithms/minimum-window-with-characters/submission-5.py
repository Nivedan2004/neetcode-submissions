class Solution:
    def minWindow(self, s: str, t: str) -> str:

        # If t is empty, return an empty string
        if t == "":
            return ""

        # countT stores the required character counts
        # window stores the current window's character counts
        countT, window = {}, {}

        # Count how many times each character appears in t
        for c in t:
            countT[c] = 1 + countT.get(c, 0)

        # have: number of character requirements satisfied
        # need: total number of distinct characters required
        have, need = 0, len(countT)

        # Store the left and right positions of the best window
        # Initially, no valid window has been found
        res, resLen = [-1, -1], float("infinity")

        # Initialize the left pointer
        l = 0

        # Move the right pointer through the string
        for r in range(len(s)):

            # Get the current character
            c = s[r]

            # Add the character to our current window
            window[c] = 1 + window.get(c, 0)

            # If we have enough occurrences of this required character
            # increase have by 1
            if c in countT and window[c] == countT[c]:
                have += 1

            # While all required characters are present
            while have == need:

                # Check if the current window is shorter
                # than our previously saved best window
                if (r - l + 1) < resLen:

                    # Save the current window's positions
                    res = [l, r]

                    # Save the current window's length
                    resLen = (r - l + 1)

                # Remove the leftmost character from the window
                window[s[l]] -= 1

                # If removing it causes a required character
                # to fall below its required count, decrease have
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1

                # Move the left pointer to shrink the window
                l += 1

        # Retrieve the shortest valid window's positions
        l, r = res

        # Return the shortest substring if found
        # Otherwise, return an empty string
        return s[l:r+1] if resLen != float("infinity") else ""

# Time Complexity: O(n + m)
# n = length of s, m = length of t
# Both pointers travel through s at most once

# Space Complexity: O(1)
# Both hashmaps store at most 52 distinct English letters
# (excluding the returned substring)