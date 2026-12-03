class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [False] * n

        count = 0
        for r in range(n - 1, -1, -1):
            for c in range(n - 1, r - 1, -1):
                dp[c] = (s[r] == s[c]) and (c - r < 2 or dp[c - 1])
                count += 1 if dp[c] else 0
        
        return count
                