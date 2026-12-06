class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0
        l = 0

        for r in range(k - 1, len(arr)):
            sum = 0
            for i in range(l, r + 1):
                sum += arr[i]
            
            if sum / k >= threshold:
                res += 1
            l += 1
        return res
        