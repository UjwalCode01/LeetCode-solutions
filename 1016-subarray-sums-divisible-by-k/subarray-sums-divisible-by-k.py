class Solution(object):
    def subarraysDivByK(self, nums, k):
        remainder_count = {0: 1}
        prefix_sum = 0
        result = 0

        for num in nums:
            prefix_sum += num
            rem = prefix_sum % k
            result += remainder_count.get(rem, 0)
            remainder_count[rem] = remainder_count.get(rem, 0) + 1

        return result