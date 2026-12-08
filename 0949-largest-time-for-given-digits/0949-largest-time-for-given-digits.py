from itertools import permutations


class Solution(object):
    def largestTimeFromDigits(self, arr):
        """
        :type arr: List[int]
        :rtype: str
        """
        best = ""

        for a, b, c, d in permutations(arr):
            hh = a * 10 + b
            mm = c * 10 + d
            if hh <= 23 and mm <= 59:
                candidate = "{:02d}:{:02d}".format(hh, mm)
                if candidate > best:
                    best = candidate

        return best