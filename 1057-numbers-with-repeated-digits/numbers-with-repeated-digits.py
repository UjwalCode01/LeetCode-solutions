class Solution(object):
    def numDupDigitsAtMostN(self, n):
        """
        :type n: int
        :rtype: int
        """
        digits = [int(d) for d in str(n)]
        length = len(digits)

        def perm(m, k):
            res = 1
            for i in range(k):
                res *= (m - i)
            return res

        unique_count = 0

        # 1. Numbers with strictly fewer digits than n
        for k in range(1, length):
            unique_count += 9 * perm(9, k - 1)

        # 2. Numbers with the same length as n that are <= n
        used = set()
        for i, d in enumerate(digits):
            start = 1 if i == 0 else 0
            for cand in range(start, d):
                if cand not in used:
                    unique_count += perm(10 - (i + 1), length - (i + 1))
            if d in used:
                break
            used.add(d)
        else:
            # n itself has all unique digits
            unique_count += 1

        return n - unique_count