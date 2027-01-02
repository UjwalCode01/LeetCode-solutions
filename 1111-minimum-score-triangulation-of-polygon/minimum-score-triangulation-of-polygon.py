class Solution(object):
    def minScoreTriangulation(self, values):
        """
        :type values: List[int]
        :rtype: int
        """
        n = len(values)
        dp = [[0] * n for _ in range(n)]

        # length = gap between i and j (at least 2 to form a triangle)
        for length in range(2, n):
            for i in range(n - length):
                j = i + length
                best = float('inf')
                for k in range(i + 1, j):
                    cost = (
                        values[i] * values[k] * values[j]
                        + dp[i][k]
                        + dp[k][j]
                    )
                    if cost < best:
                        best = cost
                dp[i][j] = best

        return dp[0][n - 1]