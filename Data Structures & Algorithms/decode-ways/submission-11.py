class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        # dp: The number of ways when i is the head.
        dp, dp1, dp2 = 0, 1, 0

        for i in range(n - 1, -1, -1):
            dp = dp1
            if s[i] == '0':
                dp = 0
            elif i < n - 1 and (s[i] == '1' or (s[i] == '2' and s[i + 1] in "0123456")):
                dp += dp2
            dp, dp1, dp2 = 0, dp, dp1
        
        return dp1

