class Solution:
    def uniquePathsWithObstacles(self, grid: List[List[int]]) -> int:
        # M = number of rows, N = number of columns
        M, N = len(grid), len(grid[0])

        # dp = one row of numbers. Each number = how many paths from that cell to the trophy.
        # Start with an imaginary row below the grid: all 0s, except the last cell is 1.
        # (that 1 gives the trophy cell its 1 path)
        dp = [0] * N
        dp[N - 1] = 1

        # go through the rows, from the bottom row up to the top row
        for r in reversed(range(M)):

            # in each row, go through the cells from right to left
            for c in reversed(range(N)):

                # this cell is an obstacle, so 0 paths can go through it
                if grid[r][c]:
                    dp[c] = 0

                # no obstacle, and there is a cell on my right:
                # my paths = what I already had (cell below me) + cell on my right
                elif c + 1 < N:
                    dp[c] = dp[c] + dp[c + 1]

                # (last column, no obstacle: nothing to add, so dp[c] stays as it is)

        # the top-left cell is the start, so its number is the answer
        return dp[0]