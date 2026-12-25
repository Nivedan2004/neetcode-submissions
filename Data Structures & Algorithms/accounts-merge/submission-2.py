class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        N = len(accounts)

        # Initially, every account is its own parent
        par = [i for i in range(N)]

        # Initially, every group contains only one account
        rank = [1] * (N)

        # Find the ultimate parent (main leader) of an account
        def find(n):
            if par[n] != n:
                # Find the ultimate parent and directly connect to it
                # This makes future searches faster (path compression)
                par[n] = find(par[n])

            return par[n]

        # Merge two accounts into the same group
        def union(n1, n2):

            # Find the ultimate parents of both accounts
            p1, p2 = find(n1), find(n2)

            # If they have the same parent, they are already connected
            if p1 == p2:
                return

            # Attach the smaller group to the bigger group
            if rank[p1] > rank[p2]:
                par[p2] = p1

                # Increase the size of the bigger group
                rank[p1] += rank[p2]
            else:
                par[p1] = p2
                rank[p2] += rank[p1]

        # STEP 1: Find and merge accounts that share emails

        # Key: Email
        # Value: Account index where we first saw the email
        emailToAccount = {}

        # Go through every account along with its index
        for i, account in enumerate(accounts):

            # Skip index 0 because it contains the person's name
            for email in account[1:]:

                # If we have already seen this email,
                # both accounts belong to the same person
                if email in emailToAccount:

                    # Merge the current account with the previous account
                    union(i, emailToAccount[email])

                else:
                    # First time seeing this email
                    # Remember which account it belongs to
                    emailToAccount[email] = i

        # STEP 2: Collect all emails under their ultimate parent

        # Key: Ultimate parent (leader)
        # Value: List of emails belonging to that leader
        emailGroup = {}

        # Go through every unique email and its account index
        for email, i in emailToAccount.items():

            # Find the ultimate parent of this account
            leader = find(i)

            # If this leader does not have a list yet,
            # create an empty list for it
            if leader not in emailGroup:
                emailGroup[leader] = []

            # Add the email to its ultimate parent's list
            emailGroup[leader].append(email)

        # STEP 3: Build the final answer

        res = []

        # Go through every leader and their collected emails
        for i, emails in emailGroup.items():

            # Get the person's name from the leader's account
            name = accounts[i][0]

            # Sort the emails alphabetically,
            # put the person's name first,
            # and add the merged account to the result
            res.append([name] + sorted(emailGroup[i]))

        return res