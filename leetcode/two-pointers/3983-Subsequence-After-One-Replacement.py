class Solution:
    def canMakeSubsequence(self, s, t):
        n = len(s)
        inf = float("inf")
        a = [0] * (n + 1)
        p = 0
        for i in range(n):
            if p == inf:
                a[i + 1] = inf
                continue
            j = t.find(s[i], p)
            p = inf if j < 0 else j + 1
            a[i + 1] = p
        b = [0] * (n + 1)
        b[n] = len(t)
        q = len(t)
        for i in range(n - 1, -1, -1):
            if q == -inf:
                b[i] = -inf
                continue
            j = t.rfind(s[i], 0, q)
            q = -inf if j < 0 else j
            b[i] = q
        return any(a[i] < b[i + 1] for i in range(n))