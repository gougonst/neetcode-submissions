class Solution:
    def countBits(self, n: int) -> List[int]:
        def count1s(num: int) -> int:
            count = 0
            while num > 0:
                count += num & 1        
                num >>= 1
            return count

        res = []
        for i in range(n + 1):
            res.append(count1s(i))
        return res
