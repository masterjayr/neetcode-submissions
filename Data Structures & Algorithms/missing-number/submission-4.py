class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        xor = n
        # [1, 2, 3]
        # i - [1, 2, 3]
        for i in range(n):
            xor ^= i ^ nums[i]
        return xor