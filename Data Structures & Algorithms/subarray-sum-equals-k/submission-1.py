class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curSum = 0
        res = 0

        prevSubarrays = defaultdict(int)

        prevSubarrays[0] = 1

        for num in nums:
            curSum += num

            diff = curSum - k

            res += prevSubarrays[diff]
            prevSubarrays[curSum] += 1
        
        return res