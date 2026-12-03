class Solution:
    def longestPalindrome(self, s: str) -> str:
        if s == "":
            return ""

        n = len(s)
        resIdx, resLen = 0, 1

        def expandAroundCorner(l: int, r: int) -> tuple:
            if l > r or l < 0 or r >= n: 
                return

            nonlocal resIdx, resLen

            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resIdx = l
                    resLen = r - l + 1

                l -= 1
                r += 1

        for i in range(n):
            expandAroundCorner(i, i)
            expandAroundCorner(i, i + 1)

        return s[resIdx : resIdx + resLen]