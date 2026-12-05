class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        a=s[::-1]
        for i in range(0,len(a)):
            if s[i]==a[i]:
                return i
        return -1
        