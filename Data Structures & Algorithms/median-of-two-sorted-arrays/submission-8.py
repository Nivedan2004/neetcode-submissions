class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        # Assign both arrays to A and B
        A, B = nums1, nums2

        # Total number of elements in both arrays
        total = len(nums1) + len(nums2)

        # Number of elements required on the left side
        half = total // 2

        # Make sure A is the smaller array
        # We perform binary search on the smaller array
        if len(B) < len(A):
            A, B = B, A

        # Initialize binary search pointers
        l, r = 0, len(A) - 1

        # Keep searching until we find the correct partition
        while True:

            # Last index included in the left partition of A
            i = (l + r) // 2

            # Last index included in the left partition of B
            # A contributes (i + 1) elements
            # B contributes the remaining elements
            # Subtract another 1 to convert the count into an index
            j = half - i - 2

            # Last element on the left side of A
            # If the left side is empty, use negative infinity
            Aleft = A[i] if i >= 0 else float("-infinity")

            # First element on the right side of A
            # If the right side is empty, use positive infinity
            Aright = A[i + 1] if (i + 1) < len(A) else float("infinity")

            # Last element on the left side of B
            # If the left side is empty, use negative infinity
            Bleft = B[j] if j >= 0 else float("-infinity")

            # First element on the right side of B
            # If the right side is empty, use positive infinity
            Bright = B[j + 1] if (j + 1) < len(B) else float("infinity")

            # Check if all elements on the left side are
            # smaller than or equal to the elements on the right
            if Aleft <= Bright and Bleft <= Aright:

                # Odd number of elements:
                # Median is the smallest element on the right
                if total % 2:
                    return min(Aright, Bright)

                # Even number of elements:
                # Average of the largest element on the left
                # and the smallest element on the right
                return (max(Aleft, Bleft) + min(Aright, Bright)) / 2

            # Too many elements from A on the left side
            # Move the partition towards the left
            elif Aleft > Bright:
                r = i - 1

            # Too few elements from A on the left side
            # Move the partition towards the right
            else:
                l = i + 1


# Time Complexity - O(log(min(m, n) + 1))
# We perform binary search on the smaller array.
# Each iteration eliminates half of the remaining search space.

# Space Complexity - O(1)
# We only use a fixed number of variables.
# No additional arrays are created.