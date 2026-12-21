from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():
                val = 0
                for p in range(i, min(i + 3, n)):
                    if not s1[p].isdigit():
                        break
                    val = val * 10 + int(s1[p])
                    if dfs(p + 1, j, diff + val):
                        return True

            if j < m and s2[j].isdigit():
                val = 0
                for p in range(j, min(j + 3, m)):
                    if not s2[p].isdigit():
                        break
                    val = val * 10 + int(s2[p])
                    if dfs(i, p + 1, diff - val):
                        return True

            if diff > 0 and j < m and s2[j].isalpha():
                if dfs(i, j + 1, diff - 1):
                    return True

            if diff < 0 and i < n and s1[i].isalpha():
                if dfs(i + 1, j, diff + 1):
                    return True

            if diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        if dfs(i + 1, j + 1, 0):
                            return True

            return False

        return dfs(0, 0, 0)