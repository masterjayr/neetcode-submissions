class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0] * (n+1)

        for i in range(1, n+1):
            currentNo = i

            while currentNo:
                output[i] += currentNo & 1
                currentNo >>= 1
            
        return output