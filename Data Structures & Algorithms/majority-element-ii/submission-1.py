class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = defaultdict(int)

        for num in nums:
            freq[num] += 1

        target_freq = len(nums) // 3

        res = []

        for num, f in freq.items():
            if f > target_freq:
                res.append(num)

        return res