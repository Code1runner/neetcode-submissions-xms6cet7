class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        k, v = 0, 0
        while v < len(t) and k <len(s):
            if s[k] == t[v]:
                k += 1
                v += 1
            else:
                k += 1
        
        if v == len(t):
            return 0
        else:
            return len(t) - v