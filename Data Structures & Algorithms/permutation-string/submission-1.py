class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        countS, countT = {}, {}

        for i in range(len(s1)):
            countS[s1[i]] = 1 + countS.get(s1[i], 0)
            countT[s2[i]] = 1 + countT.get(s2[i], 0)
            
        if countS == countT:
            return True
        
        l, r = 0, len(s1)

        while r < len(s2):
            countT[s2[l]] -= 1

            if countT[s2[l]] == 0:
                del countT[s2[l]]
            countT[s2[r]] = 1 + countT.get(s2[r], 0)
        
            if countS == countT:
                return True
            l += 1
            r += 1
        return False
