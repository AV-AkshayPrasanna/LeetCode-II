class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict, Counter

        graph = defaultdict(list)
        degree = Counter()

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        stack = [start]
        res = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                res.append(stack.pop())

        res.reverse()

        return [[res[i], res[i + 1]] for i in range(len(res) - 1)]