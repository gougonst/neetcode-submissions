class Solution:
    def longestPalindrome(self, s: str) -> str:
        if s == "":
            return ""

        n = len(s)
        dp = [False] * n

        resIdx, resLen = 0, 1

        for r in range(n - 1, -1, -1):
            for c in range(n - 1, r - 1, -1):
                dp[c] = s[r] == s[c] and (c - r < 2 or dp[c - 1])
                if dp[c] and c - r + 1 > resLen:
                    resIdx = r
                    resLen = c - r + 1
                        
        return s[resIdx : resIdx + resLen]
        