class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # l = buying day, r = selling day
        l, r = 0, 1

        # Store the maximum profit found so far
        maxP = 0

        # Go through every possible selling day
        while r < len(prices):

            # If the selling price is higher than the buying price
            if prices[l] < prices[r]:

                # Calculate the profit
                profit = prices[r] - prices[l]

                # Keep the highest profit found so far
                maxP = max(maxP, profit)

            else:
                # Found a cheaper or equal buying price
                # Move the buying pointer to this day
                l = r

            # Move to the next selling day
            r += 1

        # Return the maximum profit we could make
        return maxP