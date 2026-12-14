class Solution(object):
    def tallestBillboard(self, rods):
        """
        :type rods: List[int]
        :rtype: int
        """
        dp = {0: 0}

        for r in rods:
            cur = dict(dp)
            for diff, left in cur.items():
                # Put rod r on the left support
                new_diff_left = diff + r
                dp[new_diff_left] = max(dp.get(new_diff_left, 0), left + r)

                # Put rod r on the right support
                new_diff_right = diff - r
                dp[new_diff_right] = max(dp.get(new_diff_right, 0), left)

        return dp.get(0, 0)