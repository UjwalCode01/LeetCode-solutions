class Solution(object):
    def clumsy(self, n):
        """
        :type n: int
        :rtype: int
        """
        stack = [n]
        op = 0  # 0: '*', 1: '//', 2: '+', 3: '-'

        for num in range(n - 1, 0, -1):
            if op == 0:
                stack.append(stack.pop() * num)
            elif op == 1:
                top = stack.pop()
                # Truncate toward zero to match LeetCode's integer division semantics
                stack.append(int(top / float(num)))
            elif op == 2:
                stack.append(num)
            else:
                stack.append(-num)
            op = (op + 1) % 4

        return sum(stack)