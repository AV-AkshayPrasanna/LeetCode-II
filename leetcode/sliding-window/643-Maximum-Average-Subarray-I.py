class Solution:
    def findMaxAverage(self, nums, k):
        s = sum(nums[:k])
        ans = s

        for i in range(k, len(nums)):
            s += nums[i] - nums[i - k]
            ans = max(ans, s)

        return ans / k