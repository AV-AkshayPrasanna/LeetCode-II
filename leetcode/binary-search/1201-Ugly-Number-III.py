from math import gcd

class Solution:
    def nthUglyNumber(self, n, a, b, c):
        def l(x, y):
            return x * y // gcd(x, y)
        ab, bc, ac = l(a, b), l(b, c), l(a, c)
        abc = l(ab, c)
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            m = (lo + hi) // 2
            if m // a + m // b + m // c - m // ab - m // bc - m // ac + m // abc >= n:
                hi = m
            else:
                lo = m + 1
        return lo