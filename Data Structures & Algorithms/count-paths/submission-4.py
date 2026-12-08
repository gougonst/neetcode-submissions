class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = [[0] * n for _ in range(m)]
        memo[0][0] = 1

        def dfs(r: int, c: int) -> int:
            if r >= m or r < 0 or c >= n or c < 0:
                return 0
            if memo[r][c] != 0:
                return memo[r][c]
            
            memo[r][c] = dfs(r - 1, c) + dfs(r, c - 1)
            return memo[r][c]

        return dfs(m - 1, n - 1)