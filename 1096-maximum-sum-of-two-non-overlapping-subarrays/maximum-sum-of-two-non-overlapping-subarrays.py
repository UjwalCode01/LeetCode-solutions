class Solution(object):
    def maxSumTwoNoOverlap(self, nums, firstLen, secondLen):
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        def best_order(L, M):
            max_L = 0
            ans = 0
            # i is the end index (exclusive) of the M-length subarray
            for i in range(L + M, n + 1):
                # Best L-length subarray ending at or before (i - M)
                sum_L = prefix[i - M] - prefix[i - M - L]
                if sum_L > max_L:
                    max_L = sum_L

                # Current M-length subarray: [i - M, i)
                sum_M = prefix[i] - prefix[i - M]
                ans = max(ans, max_L + sum_M)
            return ans

        return max(best_order(firstLen, secondLen), best_order(secondLen, firstLen))