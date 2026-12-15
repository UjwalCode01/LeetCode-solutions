class Solution(object):
    def minDeletionSize(self, strs):
        """
        :type strs: List[str]
        :rtype: int
        """
        m = len(strs[0])
        dp = [1] * m

        for j in range(m):
            for i in range(j):
                if all(row[i] <= row[j] for row in strs):
                    if dp[i] + 1 > dp[j]:
                        dp[j] = dp[i] + 1

        max_kept = max(dp)
        return m - max_kept