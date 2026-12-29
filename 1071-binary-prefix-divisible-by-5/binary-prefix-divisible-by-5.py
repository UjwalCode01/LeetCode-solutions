class Solution(object):
    def prefixesDivBy5(self, nums):
        """
        :type nums: List[int]
        :rtype: List[bool]
        """
        ans = []
        rem = 0

        for bit in nums:
            rem = ((rem << 1) | bit) % 5
            ans.append(rem == 0)

        return ans