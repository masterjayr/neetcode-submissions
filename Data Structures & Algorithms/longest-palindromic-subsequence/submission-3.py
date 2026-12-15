class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        return self.lcs(s, s[::-1])

    def lcs(self, s1, s2):
        dp = [[0]*(len(s2)+1) for i in range(len(s1)+1)]

        for i in range(len(s1)-1, -1, -1):
            for j in range(len(s2)-1, -1, -1):
                if s1[i] == s2[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    right = dp[i][j+1]
                    down = dp[i+1][j]
                    dp[i][j] = max(right, down)
        return dp[0][0]

    
        