class Solution:
    def firstMatchingIndex(self, s):
        for i in range(len(s)):
            if s[i] == s[-i - 1]:
                return i
        return -1