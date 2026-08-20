class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return False

        tcount = {}

        for c in t:
            tcount[c] = 1 + tcount.get(c,0)

        window = {}

        have,need = 0, len(tcount)

        res,res_len = [-1,-1], float('inf')
        l = 0
        for r in range(len(s)):

            c = s[r]

            window[c] = 1 + window.get(c,0)

            if c in tcount and window[c] == tcount[c]:
                have += 1

            while have == need:

                if (r - l + 1) < res_len:
                    res_len = r - l + 1
                    res = [l,r]

                window[s[l]] -= 1

                if s[l] in tcount and window[s[l]] < tcount[s[l]]:
                    have -= 1

                l += 1

        
        l,r = res

        return s[l : r + 1] if res_len != float("inf") else ""