class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()

        for i in range(len(nums)):
            if k == 0 or nums[i] >= 0:
                break
            nums[i] = -nums[i]
            k -= 1

        if k % 2 == 1:
            min_idx = nums.index(min(nums))
            nums[min_idx] = -nums[min_idx]

        return sum(nums)