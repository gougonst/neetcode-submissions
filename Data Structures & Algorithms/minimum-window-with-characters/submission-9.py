class Solution:
    def minWindow(self, s: str, t: str) -> str:
        targetCount = defaultdict(int)
        for c in t:
            targetCount[c] += 1
        unique = set(t)

        matches = 0
        l, r = 0, 0
        ans = ""
        while r < len(s) and matches < len(targetCount):
            if s[r] not in unique:
                r += 1
                continue
            
            targetCount[s[r]] -= 1
            if targetCount[s[r]] == 0:
                matches += 1
            

            while l <= r and matches >= len(targetCount):
                if ans == "" or len(ans) > r - l + 1:
                    ans = s[l: r + 1]
                
                if s[l] not in unique:
                    l += 1
                    continue

                targetCount[s[l]] += 1
                if targetCount[s[l]] == 1:
                    matches -= 1
                l += 1

            r += 1
        return ans
