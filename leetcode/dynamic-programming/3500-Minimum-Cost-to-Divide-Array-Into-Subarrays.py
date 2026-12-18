class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)

        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                curr = dp[j] + pn[i] * (pc[i] - pc[j])
                if j > 0:
                    curr += k * (pc[n] - pc[j])
                dp[i] = min(dp[i], curr)

        return dp[n] + k * pc[n]