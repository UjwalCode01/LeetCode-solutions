class Solution(object):
    def validMountainArray(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        n = len(arr)
        if n < 3:
            return False

        i = 0

        # Walk up (strictly increasing)
        while i + 1 < n and arr[i] < arr[i + 1]:
            i += 1

        # Peak cannot be at the start or the end
        if i == 0 or i == n - 1:
            return False

        # Walk down (strictly decreasing)
        while i + 1 < n and arr[i] > arr[i + 1]:
            i += 1

        # Valid only if we reached the end without plateaus or reversals
        return i == n - 1