class Solution:
    def isSubsequence(self, s, t):
        i = iter(t)
        return all(c in i for c in s)