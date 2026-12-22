class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        min_value = nums[0]

        while left <= right:
            mid = (left + right) // 2
            # lesser of value 
            min_value = min(min_value, nums[mid]) 
            if nums[mid] >= nums[0]:
                left = mid + 1 
            else:
                right = mid -1

        return min_value 

## 1, 2, 3, 4
## 3, 4, 1, 2
## 4, 1, 2, 3
## 5, 1, 2, 3, 4

        