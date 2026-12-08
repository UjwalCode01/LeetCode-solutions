class Solution(object):
    def validateStackSequences(self, pushed, popped):
        """
        :type pushed: List[int]
        :type popped: List[int]
        :rtype: bool
        """
        stack = []
        pop_idx = 0

        for x in pushed:
            stack.append(x)
            while stack and pop_idx < len(popped) and stack[-1] == popped[pop_idx]:
                stack.pop()
                pop_idx += 1

        return pop_idx == len(popped)