class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        #Input: word1 = "monkeys", word2 = "money" Output: 2
        #insert-dfs(i, j+1)
        #delete-dfs(i+1, j)
        #replace-dfs(i+1, j+1)
        #base-case -> 
        cache = {}
        def dfs(i, j):
            if (i, j) in cache:
                return cache[(i,j)]
            if i == len(word1) and j == len(word2):
                return 0
            
            if i == len(word1):
                return len(word2) - j
            
            if j == len(word2):
                return len(word1) - i

            if word1[i] == word2[j]:
                cache[(i, j)] = dfs(i+1, j+1)
            else:
                right = dfs(i, j+1)
                down = dfs(i+1, j)
                diag = dfs(i+1, j+1)
                cache[(i,j)] = 1 + min(right, down, diag)
            
            return cache[(i, j)]
        
        return dfs(0, 0)


