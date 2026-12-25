class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}

        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            
            if key not in hashMap:
                hashMap[key] = []
            hashMap[key].append(strs[i])
        return list(hashMap.values())

        