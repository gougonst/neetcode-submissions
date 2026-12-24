class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s2)

        targetCount = defaultdict(int)
        for c in s1:
            targetCount[c] += 1

        unique = set(s1)

        l, r = 0, 0
        while l < n and r < n:
            if s2[r] not in unique:
                while l < r:
                    targetCount[s2[l]] += 1
                    l += 1
                l += 1
                r += 1
                continue
            
            targetCount[s2[r]] -= 1
            while targetCount[s2[r]] < 0:
                targetCount[s2[l]] += 1
                l += 1

            if targetCount[s2[r]] == 0:
                del targetCount[s2[r]]
                if not targetCount:
                    return True
            
            r += 1

        return False