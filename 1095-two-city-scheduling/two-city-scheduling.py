class Solution(object):
    def twoCitySchedCost(self, costs):
        # Sort by (aCost - bCost)
        costs.sort(key=lambda x: x[0] - x[1])
        
        n = len(costs) // 2
        total_cost = 0
        
        # First n go to City A, remaining n go to City B
        for i in range(n):
            total_cost += costs[i][0] + costs[i + n][1]
            
        return total_cost