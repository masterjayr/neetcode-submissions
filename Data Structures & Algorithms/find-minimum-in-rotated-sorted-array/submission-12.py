class Solution:
    def findMin(self, nums: List[int]) -> int:
        # example - Input: nums = [3,4,5,6,1,2] Output: 1

        l, r = 0, len(nums) - 1
        minVal = nums[0]
        while l <= r:

            if nums[l] < nums[r]:
                return min(minVal, nums[l])

            mid = (l + r) // 2
            minVal = min(minVal, nums[mid])
            # nums = [3,4,5,6,1,2]
            if nums[l] <= nums[mid]:
                l = mid + 1
            else:
                r = mid - 1
        return minVal
            



