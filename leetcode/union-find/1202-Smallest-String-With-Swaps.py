from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        p = list(range(len(s)))
        def f(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for a, b in pairs:
            p[f(a)] = f(b)
        g = defaultdict(list)
        for i in range(len(s)):
            g[f(i)].append(i)
        r = list(s)
        for idx in g.values():
            for i, c in zip(idx, sorted(s[i] for i in idx)):
                r[i] = c
        return "".join(r)