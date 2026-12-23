from collections import defaultdict


class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def at_most(max_k):
            if max_k <= 0:
                return 0
            freq = defaultdict(int)
            left = 0
            total = 0

            for right, val in enumerate(nums):
                freq[val] += 1
                while len(freq) > max_k:
                    left_val = nums[left]
                    freq[left_val] -= 1
                    if freq[left_val] == 0:
                        del freq[left_val]
                    left += 1
                total += right - left + 1

            return total

        return at_most(k) - at_most(k - 1)