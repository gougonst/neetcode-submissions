class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tCount = {}
        window = {}
        for c in t:
            tCount[c] = tCount.get(c, 0) + 1
        have, need = 0, len(tCount)
        substr, substrLen = 0, float("inf")

        l = 0
        for r in range(len(s)):
            c = s[r]
            if c in tCount:
                window[c] = window.get(c, 0) + 1
                if window[c] == tCount[c]:
                    have += 1

            while have == need:
                if substrLen > r - l + 1:
                    substr = l
                    substrLen = r - l + 1
                c = s[l]
                if c in tCount:
                    window[c] -= 1
                    if window[c] < tCount[c]:
                        have -= 1
                l += 1

        return "" if substrLen == float("inf") else s[substr: substr + substrLen]