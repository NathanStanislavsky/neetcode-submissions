class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def swap(i, j):
            tmp = nums[j]
            nums[j] = nums[i]
            nums[i] = tmp

        current = 0
        i = 0

        while i < len(nums):
            if nums[i] != current:
                j = i + 1 

                while j < len(nums) and nums[j] != current:
                    j += 1

                if j == len(nums):
                    current += 1
                    continue
                
                swap(i, j)
            i += 1
                