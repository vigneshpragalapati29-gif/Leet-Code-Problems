
class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        h = x
        res = 0

        while l <= h:
            m = (l+h)//2

            if m*m == x:
                return m

            elif m*m > x:
                h = m-1

            else:
                res = m
                l = m+1

        return res
