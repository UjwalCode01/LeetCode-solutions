class Solution(object):
    def numMovesStonesII(self, stones):
        """
        :type stones: List[int]
        :rtype: List[int]
        """
        s = sorted(stones)
        n = len(s)

        # Maximum moves
        total_span = s[-1] - s[0] + 1 - n
        loss = min(s[1] - s[0] - 1, s[-1] - s[-2] - 1)
        max_moves = total_span - loss

        # Minimum moves via sliding window
        min_moves = n
        i = 0
        for j in range(n):
            while s[j] - s[i] + 1 > n:
                i += 1

            count = j - i + 1
            if count == n - 1 and s[j] - s[i] + 1 == n - 1:
                moves = 2
            else:
                moves = n - count

            if moves < min_moves:
                min_moves = moves

        return [min_moves, max_moves]