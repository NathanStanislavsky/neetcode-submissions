class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(arr1, arr2):
            res = []

            i, j = 0, 0

            while (i < len(arr1) and j < len(arr2)):
                if arr1[i] < arr2[j]:
                    res.append(arr1[i])
                    i += 1
                elif arr1[i] > arr2[j]:
                    res.append(arr2[j])
                    j += 1
                else:
                    res.append(arr1[i])
                    res.append(arr2[j])
                    i += 1
                    j += 1

            while i < len(arr1):
                res.append(arr1[i])
                i += 1
            
            while j < len(arr2):
                res.append(arr2[j])
                j += 1

            return res

        def merge_sort(arr):
            m = len(arr) // 2

            if m == 0:
                return arr
            else:
                left = merge_sort(arr[:m])
                right = merge_sort(arr[m:])

                return merge(left, right)
        
        if not nums:
            return

        return merge_sort(nums)