class Solution(object):

    def mincostTickets(self, days, costs):
        travel_days = set(days)
        last_day = days[-1]
        dp = [0] * (last_day + 1)

        for d in range(1, last_day + 1):
            if d not in travel_days:
                dp[d] = dp[d - 1]
            else:
                cost_1 = dp[d - 1] + costs[0]
                cost_7 = dp[max(0, d - 7)] + costs[1]
                cost_30 = dp[max(0, d - 30)] + costs[2]
                dp[d] = min(cost_1, cost_7, cost_30)

        return dp[last_day]