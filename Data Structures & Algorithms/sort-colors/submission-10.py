class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def swap(i, j):
            tmp = nums[j]
            nums[j] = nums[i]
            nums[i] = tmp

        i, j, k = 0, 0, len(nums) - 1

        while j <= k:
            if nums[j] == 0:
                swap(i, j)
                i += 1
                j += 1
            elif nums[j] == 1:
                j += 1
            else:
                swap(j, k)
                k -= 1