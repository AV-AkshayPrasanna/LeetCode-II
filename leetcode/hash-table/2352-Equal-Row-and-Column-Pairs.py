class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        rows = Counter(map(tuple, grid))
        cols = Counter(tuple(col) for col in zip(*grid))

        return sum(rows[key] * cols[key] for key in rows)