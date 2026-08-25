class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        L = 0
        charset = set()
        maxlen = 0
        for R in range(len(s)):

            while s[R] in charset:
                charset.remove(s[L])
                L += 1

            charset.add(s[R])
            maxlen = max(maxlen,R - L + 1)

        return maxlen