class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = 0
        coverage = 0
        extra_end = -1

        for i in range(n):
            coverage += diff[i]

            if coverage > 0 or i <= extra_end:
                continue

            ans += 1
            extra_end = min(n - 1, i + 2)

        return ans