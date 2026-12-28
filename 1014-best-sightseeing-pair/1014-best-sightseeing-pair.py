class Solution(object):
    def maxScoreSightseeingPair(self, values):
        best_i = values[0]  # values[0] + 0
        ans = 0

        for j in range(1, len(values)):
            ans = max(ans, best_i + values[j] - j)
            best_i = max(best_i, values[j] + j)

        return ans