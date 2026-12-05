from collections import Counter

class Solution:
    def maxOperations(self, nums, k):
        c = Counter()
        r = 0
        for x in nums:
            if c[k - x] > 0:
                c[k - x] -= 1
                r += 1
            else:
                c[x] += 1
        return r