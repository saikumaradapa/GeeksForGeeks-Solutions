class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        res = 0 
        n, m = len(s1), len(s2)
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        for i in range(1, n+1):
            for j in range(1, m+1):
                if s1[i-1] == s2[j-1]:
                    dp[i][j] = 1 + dp[i-1][j-1]  
                    res = max(res, dp[i][j])
                else:
                    dp[i][j] = 0 

        return res

# tabulation method        
