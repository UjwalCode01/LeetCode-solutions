class Solution(object):
    def minDominoRotations(self, tops, bottoms):
        """
        :type tops: List[int]
        :type bottoms: List[int]
        :rtype: int
        """
        def check(target):
            rot_top = 0
            rot_bottom = 0
            for t, b in zip(tops, bottoms):
                if t != target and b != target:
                    return float('inf')
                if t != target:
                    rot_top += 1
                if b != target:
                    rot_bottom += 1
            return min(rot_top, rot_bottom)

        ans = min(check(tops[0]), check(bottoms[0]))
        return -1 if ans == float('inf') else ans