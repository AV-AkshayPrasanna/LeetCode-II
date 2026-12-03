from collections import deque, defaultdict

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        g = group[:]
        for i in range(n):
            if g[i] == -1:
                g[i] = m
                m += 1
        def topo(nodes, e):
            d = {x: 0 for x in nodes}
            for u in nodes:
                for v in e[u]:
                    d[v] += 1
            q = deque(x for x in nodes if not d[x])
            r = []
            while q:
                u = q.popleft()
                r.append(u)
                for v in e[u]:
                    d[v] -= 1
                    if not d[v]:
                        q.append(v)
            return r if len(r) == len(nodes) else []
        ie = defaultdict(list)
        ge = defaultdict(list)
        for i in range(n):
            for b in beforeItems[i]:
                if g[b] == g[i]:
                    ie[b].append(i)
                else:
                    ge[g[b]].append(g[i])
        go = topo(list(range(m)), ge)
        if not go:
            return []
        mem = defaultdict(list)
        for i in range(n):
            mem[g[i]].append(i)
        r = []
        for x in go:
            o = topo(mem[x], ie)
            if len(o) != len(mem[x]):
                return []
            r += o
        return r