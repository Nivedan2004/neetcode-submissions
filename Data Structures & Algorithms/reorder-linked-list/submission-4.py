class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # Step 1: Find the middle of the linked list
        slow, fast = head, head.next

        # Slow moves one step and fast moves two steps
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Separate and reverse the second half

        # Store the beginning of the second half
        second = slow.next

        # Disconnect the two halves and initialize prev
        prev = slow.next = None

        # Reverse the second half
        while second:

            # Save the next node before changing the connection
            temp = second.next

            # Make the current node point backwards
            second.next = prev

            # Move prev to the current node
            prev = second

            # Move second to the next node
            second = temp

        # Step 3: Merge both halves alternately

        # First points to the original first half
        # Second points to the reversed second half
        first, second = head, prev

        # Continue until the second half is empty
        while second:

            # Save the next nodes so we don't lose them
            temp1, temp2 = first.next, second.next

            # Connect a node from the first half
            # to a node from the second half
            first.next = second

            # Connect it back to the next node in the first half
            second.next = temp1

            # Move both pointers to their next nodes
            first, second = temp1, temp2

        # No return needed because we modify the original list


# Time Complexity: O(n)
# Finding the middle, reversing and merging take linear time.

# Space Complexity: O(1)
# We only use pointers and no additional data structures.