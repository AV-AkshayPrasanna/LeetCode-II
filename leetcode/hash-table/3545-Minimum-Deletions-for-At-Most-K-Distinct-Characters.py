class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted([s.count(ch) for ch in set(s)])
        return sum(freq[:max(0, len(freq) - k)])