from collections import defaultdict

class Solution(object):

    def countTriplets(self, nums):
        pair_counts = defaultdict(int)
        for a in nums:
            for b in nums:
                pair_counts[a & b] += 1

        total = 0
        for mask, freq in pair_counts.items():
            for num in nums:
                if (mask & num) == 0:
                    total += freq
        return total