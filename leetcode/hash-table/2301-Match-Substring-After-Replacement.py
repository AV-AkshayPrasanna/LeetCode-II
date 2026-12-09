
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}

        for a, b in mappings:
            mp.setdefault(a, set()).add(b)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    break
            else:
                return True

        return False
