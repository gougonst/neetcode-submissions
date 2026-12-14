class Solution:
    def reverseBits(self, n: int) -> int:
        bits = [0] * 32

        i = 0
        while n > 0:
            bits[i] = n & 1
            n >>= 1
            i += 1
            
        res = 0
        for i in range(32):
            res <<= 1
            res += bits[i]
        return res
            
