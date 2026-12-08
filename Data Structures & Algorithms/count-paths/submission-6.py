class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp1, dp2 = [0] * n, [0] * n
        dp1[0] = 1

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue
                left = 0 if c == 0 else dp1[c - 1]
                up = 0 if r == 0 else dp2[c]
                dp1[c] = left + up
            dp1, dp2 = [0] * n, dp1

        return dp2[n - 1]