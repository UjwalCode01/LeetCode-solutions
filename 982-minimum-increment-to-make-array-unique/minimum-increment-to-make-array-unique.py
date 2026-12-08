class Solution(object):
    def minIncrementForUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        moves = 0
        prev = -1

        for num in nums:
            if num <= prev:
                target = prev + 1
                moves += target - num
                prev = target
            else:
                prev = num

        return moves