class Solution(object):
    def baseNeg2(self, n):
        """
        :type n: int
        :rtype: str
        """
        if n == 0:
            return "0"

        digits = []
        while n != 0:
            digits.append(str(n & 1))
            n = -(n >> 1)

        return "".join(reversed(digits))