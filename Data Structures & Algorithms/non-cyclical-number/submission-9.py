class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumOfSquares(n)
        
        while slow != fast:
            slow = self.sumOfSquares(slow)
            fast = self.sumOfSquares(self.sumOfSquares(fast))
        return True if fast == 1 else False

    def sumOfSquares(self, n):
        output = 0

        while n:
            digit = n % 10
            output += digit ** 2
            n //= 10

        return output