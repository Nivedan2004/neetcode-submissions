class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        # Store the largest area found so far
        maxArea = 0

        # Store (starting index, height) of each rectangle
        stack = []

        # Go through every bar
        for i, h in enumerate(heights):

            # Initially, the rectangle starts at the current index
            start = i

            # If the current bar is shorter than the last bar
            # in the stack, the taller rectangle cannot continue
            while stack and stack[-1][1] > h:

                # Remove the taller rectangle from the stack
                index, height = stack.pop()

                # Calculate its area: height * width
                # Width = current index - starting index
                maxArea = max(maxArea, height * (i - index))

                # The shorter rectangle can extend backwards
                # to where the taller rectangle started
                start = index

            # Save the current rectangle with its earliest
            # possible starting index
            stack.append((start, h))

        # Some rectangles are still in the stack because
        # they never encountered a shorter bar to their right
        for i, h in stack:

            # These rectangles can extend to the end of the array
            # Width = length of array - starting index
            maxArea = max(maxArea, h * (len(heights) - i))

        # Return the largest rectangle area found
        return maxArea