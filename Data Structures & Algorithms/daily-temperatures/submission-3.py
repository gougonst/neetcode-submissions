class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        monoStack = [(temperatures[0], 0)]

        for i in range(1, n):
            curTemp = temperatures[i]
            while monoStack and curTemp > monoStack[-1][0]:
                prevIdx = monoStack[-1][1]
                res[prevIdx] = i - prevIdx
                monoStack.pop()
            monoStack.append((curTemp, i))
        return res