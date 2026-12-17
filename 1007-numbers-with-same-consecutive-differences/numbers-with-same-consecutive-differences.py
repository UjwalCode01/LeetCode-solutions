class Solution(object):
    def numsSameConsecDiff(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[int]
        """
        # Start with all valid first digits (1 to 9, no leading zeros)
        curr = list(range(1, 10))
        
        # Build the remaining n - 1 digits level by level
        for _ in range(n - 1):
            next_level = []
            for num in curr:
                last_digit = num % 10
                
                # Next possible digits are last_digit + k and last_digit - k
                # Using a set avoids duplicates when k == 0
                next_digits = {last_digit + k, last_digit - k}
                
                for d in next_digits:
                    if 0 <= d <= 9:
                        next_level.append(num * 10 + d)
            curr = next_level
            
        return curr