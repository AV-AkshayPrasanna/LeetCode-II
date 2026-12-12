class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs, reverse=True)
        return 100000 * abs(nums[0]) * abs(nums[1])