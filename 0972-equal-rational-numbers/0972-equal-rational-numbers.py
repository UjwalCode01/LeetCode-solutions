from fractions import Fraction


class Solution(object):
    def isRationalEqual(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        def to_fraction(num_str):
            if "(" in num_str:
                base, repeat = num_str.split("(")
                repeat = repeat[:-1]  # strip trailing ')'
            else:
                base, repeat = num_str, ""

            if "." in base:
                integer, non_repeat = base.split(".")
            else:
                integer, non_repeat = base, ""

            k = len(non_repeat)
            value = Fraction(int(integer + non_repeat), 10 ** k)

            if repeat:
                m = len(repeat)
                value += Fraction(int(repeat), (10 ** k) * (10 ** m - 1))

            return value

        return to_fraction(s) == to_fraction(t)