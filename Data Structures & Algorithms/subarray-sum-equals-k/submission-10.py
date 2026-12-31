class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        prefix = 0
        hashMap = {0 : 1} 

        for n in nums:
            prefix += n

            diff = prefix - k
            res += hashMap.get(diff, 0)

            hashMap[prefix] = 1 + hashMap.get(prefix, 0)
        return res
        
        