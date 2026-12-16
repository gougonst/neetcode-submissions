class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0

        for i in range(32):
            aBit, bBit = a & 1, b & 1
            bit = aBit ^ bBit ^ carry
            carry = (aBit & bBit) | (aBit & carry) | (carry & bBit)
            a >>= 1
            b >>= 1
            res |= bit << i

        if res > 0x7FFFFFFF:
            res = ~(res ^ 0xFFFFFFFF)

        return res