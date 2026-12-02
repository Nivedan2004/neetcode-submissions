class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # make a grid of 0s: (len(text1) + 1) rows and (len(text2) + 1) columns
        # the extra row and column are the "string is used up" case, so they stay 0
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]

        # i = position in text1, going from the last letter back to the first
        for i in range(len(text1) - 1, -1, -1):
            # j = position in text2, going from the last letter back to the first
            for j in range(len(text2) - 1, -1, -1):
                # the two letters match: use them (+1) and solve the rest of both strings
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                # they don't match: skip one letter, and take whichever is better
                else:
                    dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])

        # top-left cell = both strings from the very start = the answer
        return dp[0][0]