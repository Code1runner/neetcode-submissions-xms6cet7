class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        h = []
        ans = []
        vowels = ["a", "e", "i", "o", "u" ]
        for w in words:
            c = 0
            if w[0] in vowels and w[-1] in vowels:
                c += 1
            h.append(c)
        for q in queries:
            ans.append(sum(h[q[0]:q[1]+1]))
        
        return ans
            