class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d={}
        left=0
        best=0
        for i,ch in enumerate(s):
            if ch in d and d[ch]>=left:
                left=d[ch]+1
            d[ch]=i
            best=max(best,i-left+1)
        return best