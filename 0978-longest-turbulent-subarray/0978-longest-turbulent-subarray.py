class Solution(object):
    def maxTurbulenceSize(self, arr):
        n = len(arr)
        if n <= 1:
            return n

        up = 1
        down = 1
        best = 1

        for i in range(1, n):
            if arr[i - 1] < arr[i]:
                up = down + 1
                down = 1
            elif arr[i - 1] > arr[i]:
                down = up + 1
                up = 1
            else:
                up = 1
                down = 1
            best = max(best, up, down)

        return best