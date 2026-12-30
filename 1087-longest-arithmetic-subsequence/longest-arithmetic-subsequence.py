class Solution(object):
    def longestArithSeqLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        dp = [{} for _ in range(n)]
        best = 2

        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]
                length = dp[j].get(diff, 1) + 1
                if length > dp[i].get(diff, 0):
                    dp[i][diff] = length
                if length > best:
                    best = length

        return best