class Solution:
    def longestPalindrome(self, s: str) -> str:
        if s == "":
            return ""

        n = len(s)
        dp = [[False] * n for _ in range(n)]

        resIdx, resLen = 0, 1

        for r in range(n - 1, -1, -1):
            for c in range(r, n):
                if s[r] != s[c]:
                    continue
                if c - r < 2 or dp[r + 1][c - 1]:
                    dp[r][c] = True
                    if c - r + 1 > resLen:
                        resIdx = r
                        resLen = c - r + 1
        
        return s[resIdx : resIdx + resLen]
        