class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tCounter = Counter(t)
        remain = set(t)
        l, r = 0, 0
        n = len(s)
        substr = (0, float("inf"))

        while r < n:
            while r < n and remain:
                if s[r] in tCounter:
                    tCounter[s[r]] -= 1
                    if tCounter[s[r]] == 0:
                        remain.discard(s[r])
                r += 1

            while l <= r and not remain:
                if substr[1] - substr[0] > r - l:
                    substr = (l, r)
                if s[l] in tCounter:
                    tCounter[s[l]] += 1
                    if tCounter[s[l]] == 1:
                        remain.add(s[l])
                l += 1

        return "" if substr[1] == float("inf") else s[substr[0]: substr[1]]
                
                