class Solution(object):
    def maxWidthRamp(self, nums):
        stack = []
        # Step 1: Build a decreasing stack of candidate left indices
        for i, val in enumerate(nums):
            if not stack or nums[stack[-1]] > val:
                stack.append(i)

        max_width = 0
        # Step 2: Scan right index j from right to left
        for j in range(len(nums) - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[j]:
                i = stack.pop()
                max_width = max(max_width, j - i)

        return max_width