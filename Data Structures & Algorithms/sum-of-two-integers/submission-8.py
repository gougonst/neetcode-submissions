class Solution:
    def getSum(self, a: int, b: int) -> int:
        carry = 0
        mask = 0xFFFFFFFF

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry & mask

        return ~(a ^ mask) if a > 0x7FFFFFFF else a