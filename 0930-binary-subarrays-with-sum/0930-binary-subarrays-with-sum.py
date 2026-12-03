class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        count = {0: 1}
        curr_sum = 0
        ans = 0
        for x in nums:
            curr_sum += x
            ans += count.get(curr_sum - goal, 0)
            count[curr_sum] = count.get(curr_sum, 0) + 1
        return ans