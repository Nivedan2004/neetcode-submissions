class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        N = len(accounts)
        par = [i for i in range(N)]
        rank = [1] * (N)

        def find(n):
            if par[n] != n:
                par[n] = find(par[n])
            return par[n]
        
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            if p1 == p2:
                return 
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            else:
                par[p1] = p2
                rank[p2] += rank[p1]
        
        emailToAccount = {}
        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in emailToAccount:
                    union(i, emailToAccount[email])
                else:
                    emailToAccount[email] = i
                
        emailGroup = {}
        for email, i in emailToAccount.items():
            leader = find(i)
            if leader not in emailGroup:
                emailGroup[leader] = []

            emailGroup[leader].append(email)

        res = []
        for i, emails in emailGroup.items():
            name = accounts[i][0]
            res.append([name] + sorted(emailGroup[i]))
        return res



        