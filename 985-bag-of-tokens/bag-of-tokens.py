class Solution(object):
    def bagOfTokensScore(self, tokens, power):
        """
        :type tokens: List[int]
        :type power: int
        :rtype: int
        """
        tokens.sort()
        left, right = 0, len(tokens) - 1
        score = 0
        max_score = 0

        while left <= right:
            if power >= tokens[left]:
                power -= tokens[left]
                score += 1
                left += 1
                if score > max_score:
                    max_score = score
            elif score >= 1 and left < right:
                power += tokens[right]
                score -= 1
                right -= 1
            else:
                break

        return max_score