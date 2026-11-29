class Solution:
    def climbStairs(self, n: int) -> int:
        # one = ways to reach the current step
        # two = ways to reach the step just before it
        # at the start: 1 way to reach step 0 (do nothing), 1 way to reach step 1
        one, two = 1, 1

        # we already know steps 0 and 1, so we only build up n - 1 more steps
        for i in range(n - 1):
            # save the current "one" before we overwrite it
            temp = one

            # ways to reach the next step = ways from 1 step back + ways from 2 steps back
            one = one + two

            # slide forward: the old "one" is now the step before the new one
            two = temp

        # "one" now holds the ways to reach step n
        return one