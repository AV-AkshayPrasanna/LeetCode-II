class Solution:
    def longestOnes(self, nums, k):
        left = 0
        ans = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                k -= 1

            while k < 0:
                if nums[left] == 0:
                    k += 1
                left += 1

            ans = max(ans, right - left + 1)

        return ans