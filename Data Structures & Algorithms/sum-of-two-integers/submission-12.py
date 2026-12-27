class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        while b != 0:
            tmp = ((a & b) << 1 ) & MASK
            a = (a ^ b) & MASK
            b = tmp
        return a if a <= 0x7FFFFFFF else ~(a ^ MASK)