class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        count = 0

        def expandAroundCenter(l: int, r: int) -> int:
            localCount = 0

            while l >= 0 and r < n and s[l] == s[r]:
                localCount += 1
                l -= 1
                r += 1

            return localCount
        

        for i in range(n):
            count += expandAroundCenter(i, i)
            count += expandAroundCenter(i, i + 1)

        return count
                