class Solution:
    def longestPalindrome(self, s: str) -> str:
        def maxIndices(i1: tuple[int], i2: tuple[int]) -> tuple[int]:
            if i1[1] - i1[0] > i2[1] - i2[0]:
                return i1
            return i2


        longestIndices = (0, 0)
        for i in range(len(s) - 1):
            oddIndices = self.expandedLength(s, i, i)
            evenIndices = self.expandedLength(s, i, i + 1)
            longestIndices = maxIndices(
                longestIndices, 
                maxIndices(
                    oddIndices, 
                    evenIndices
                )
            )
        longestIndices = maxIndices(
            longestIndices, 
            self.expandedLength(s, len(s) - 1, len(s) - 1)
        )
        return s[longestIndices[0]:longestIndices[1] + 1]


    def expandedLength(self, s: str, l: int, r: int) -> tuple[int]:
        while l >= 0 and r < len(s):
            if s[l] != s[r]:
                break
            l -= 1
            r += 1
        
        return (l + 1, r - 1)
