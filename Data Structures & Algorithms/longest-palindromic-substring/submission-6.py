class Solution:
    def longestPalindrome(self, s: str) -> str:
        if s == "":
            return ""

        n = len(s)
        nextRow = [False] * n

        resIdx, resLen = 0, 1

        for r in range(n - 1, -1, -1):
            currRow = [False] * n
            for c in range(r, n):
                if s[r] != s[c]:
                    continue
                if c - r < 2 or nextRow[c - 1]:
                    currRow[c] = True
                    if c - r + 1 > resLen:
                        resIdx = r
                        resLen = c - r + 1
            nextRow = currRow
        
        return s[resIdx : resIdx + resLen]
        