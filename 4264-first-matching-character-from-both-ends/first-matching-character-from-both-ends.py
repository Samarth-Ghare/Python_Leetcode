class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        l=0
        for i in range(len(s)-1,-1,-1):
            if s[l]==s[i]:
                return l
            l+=1
        return -1