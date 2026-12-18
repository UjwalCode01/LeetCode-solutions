class Solution(object):
    def powerfulIntegers(self, x, y, bound):
        """
        :type x: int
        :type y: int
        :type bound: int
        :rtype: List[int]
        """
        if bound < 2:
            return []

        powers_x = [1]
        if x > 1:
            val = x
            while val < bound:
                powers_x.append(val)
                val *= x

        powers_y = [1]
        if y > 1:
            val = y
            while val < bound:
                powers_y.append(val)
                val *= y

        result = set()
        for px in powers_x:
            for py in powers_y:
                total = px + py
                if total <= bound:
                    result.add(total)
                else:
                    break

        return list(result)