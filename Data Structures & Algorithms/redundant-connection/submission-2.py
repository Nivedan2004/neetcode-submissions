class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # Total number of nodes in this problem
        N = len(edges)

        # Initially, every node is its own parent (boss)
        # Example: [0, 1, 2, 3, 4]
        # Index 0 is unused because nodes start from 1
        par = [i for i in range(N + 1)]

        # Initially, every group has only one node
        # Example: [1, 1, 1, 1, 1]
        rank = [1] * (N + 1)


        # FIND: Find the ultimate boss of a node
        def find(n):

            # If the node is not its own boss
            if n != par[n]:

                # Keep following its parents until we find
                # the ultimate boss of the group
                # Then directly connect the node to that boss
                # This is called path compression
                par[n] = find(par[n])

            # Return the ultimate boss
            return par[n]


        # UNION: Combine two groups into one group
        def union(n1, n2):

            # Find the ultimate bosses of both nodes
            p1, p2 = find(n1), find(n2)

            # If both nodes have the same boss,
            # they already belong to the same group
            # Connecting them again would create a cycle
            if p1 == p2:
                return False

            # If group 1 is bigger than group 2
            if rank[p1] > rank[p2]:

                # Make group 1's boss the parent of group 2's boss
                par[p2] = p1

                # Add group 2's size to group 1's size
                rank[p1] += rank[p2]

            else:

                # Make group 2's boss the parent of group 1's boss
                par[p1] = p2

                # Add group 1's size to group 2's size
                rank[p2] += rank[p1]

            # Both groups were successfully combined
            # No cycle was created
            return True


        # Go through every connection in the input
        for n1, n2 in edges:

            # Try connecting the two nodes
            # If union returns False, a cycle would be created
            if not union(n1, n2):

                # Return the connection responsible for the cycle
                return [n1, n2]
                