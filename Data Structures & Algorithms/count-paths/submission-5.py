class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue
                left = 0 if c == 0 else dp[r][c - 1]
                up = 0 if r == 0 else dp[r - 1][c]
                dp[r][c] = left + up

        return dp[m - 1][n - 1]