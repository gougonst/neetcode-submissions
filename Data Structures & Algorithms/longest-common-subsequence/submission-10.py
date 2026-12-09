class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)
        dp1, dp2 = [0] * (n + 1), [0] * (n + 1)

        for r in range(1, m + 1):
            for c in range(1, n + 1):
                if text1[c - 1] == text2[r - 1]:
                    dp1[c] = 1 + dp2[c - 1]
                else:
                    dp1[c] = max(dp2[c], dp1[c - 1])
            dp1, dp2 = [0] * (n + 1), dp1

        return dp2[n]

