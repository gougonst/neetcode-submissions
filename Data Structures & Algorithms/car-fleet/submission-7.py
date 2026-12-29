class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posWithIdx = sorted([(pos, i) for i, pos in enumerate(position)])

        fleetCount = 0

        while posWithIdx:
            fleetCount += 1

            headPos, headIdx = posWithIdx.pop()
            headHours = (target - headPos) / speed[headIdx]

            while posWithIdx:
                pos, i = posWithIdx[-1]
                hours = (target - pos) / speed[i]
                if hours > headHours:
                    break
                
                posWithIdx.pop()

            
        return fleetCount