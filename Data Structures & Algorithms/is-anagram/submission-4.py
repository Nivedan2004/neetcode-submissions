class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # If the strings have different lengths,
        # they cannot be anagrams
        if len(s) != len(t):
            return False

        # Create two HashMaps to count characters
        # countS stores character frequencies of s
        # countT stores character frequencies of t
        countS, countT = {}, {}

        # Go through every character in both strings
        for i in range(len(s)):

            # Get the existing count of the character and add 1
            # If the character doesn't exist, start from 0
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)

        # Go through every unique character in countS
        for c in countS:

            # Compare the character's frequency in both HashMaps
            # If the character doesn't exist in countT, get 0
            if countS[c] != countT.get(c, 0):
                return False

        # If all character frequencies match,
        # both strings are anagrams
        return True