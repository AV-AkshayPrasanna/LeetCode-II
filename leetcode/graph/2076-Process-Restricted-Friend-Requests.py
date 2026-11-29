class Solution:
    def friendRequests(self, n, restrictions, requests):
        p = list(range(n))
        def f(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        r = []
        for u, v in requests:
            a, b = f(u), f(v)
            ok = True
            if a != b:
                for x, y in restrictions:
                    c, d = f(x), f(y)
                    if (c == a and d == b) or (c == b and d == a):
                        ok = False
                        break
                if ok:
                    p[a] = b
            r.append(ok)
        return r