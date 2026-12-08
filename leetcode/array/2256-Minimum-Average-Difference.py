class Solution:
    def minimumAverageDifference(self, nums):
        total = sum(nums)
        left = 0
        ans = float('inf')
        idx = 0
        n = len(nums)

        for i in range(n):
            left += nums[i]
            right = total - left

            a = left // (i + 1)
            b = right // (n - i - 1) if i != n - 1 else 0

            diff = abs(a - b)

            if diff < ans:
                ans = diff
                idx = i

        return idx