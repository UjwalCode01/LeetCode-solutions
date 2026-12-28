class Solution(object):
    def queryString(self, s, n):
        # Quick impossible check for large n relative to string length
        if n > len(s) * 2:
            return False

        for i in range(n, 0, -1):
            if bin(i)[2:] not in s:
                return False

        return True