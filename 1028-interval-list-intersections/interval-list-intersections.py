class Solution(object):
    def intervalIntersection(self, firstList, secondList):
        """
        :type firstList: List[List[int]]
        :type secondList: List[List[int]]
        :rtype: List[List[int]]
        """
        i = j = 0
        res = []

        while i < len(firstList) and j < len(secondList):
            start1, end1 = firstList[i]
            start2, end2 = secondList[j]

            lo = max(start1, start2)
            hi = min(end1, end2)

            if lo <= hi:
                res.append([lo, hi])

            if end1 < end2:
                i += 1
            else:
                j += 1

        return res