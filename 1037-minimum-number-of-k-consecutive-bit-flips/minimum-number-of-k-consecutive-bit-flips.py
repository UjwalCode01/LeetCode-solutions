class Solution(object):
    def minKBitFlips(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        flip_parity = 0
        ans = 0

        for i in range(n):
            # Expire a flip that started at i - k
            if i >= k and nums[i - k] > 1:
                flip_parity ^= 1
                nums[i - k] -= 2  # optional: restore original array

            # Current effective bit at index i
            effective = nums[i] ^ flip_parity
            if effective == 0:
                if i + k > n:
                    return -1
                nums[i] += 2      # mark that a k-flip starts at i
                flip_parity ^= 1
                ans += 1

        return ans