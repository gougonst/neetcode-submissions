class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posWithIdx = sorted([(pos, i) for i, pos in enumerate(position)], reverse=True)

        s = []

        for pos, i in posWithIdx:
            s.append((target - pos) / speed[i])
            if len(s) >= 2 and s[-1] <= s[-2]:
                s.pop()
            
        return len(s)