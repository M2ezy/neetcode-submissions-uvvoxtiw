class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        l = 0
        r = 0
        while l < len(word1) and r < len(word2):
            res.append(word1[l])
            l += 1
            res.append(word2[r])
            r += 1
        res.extend(word1[l:])
        res.extend(word2[r:])
        return "".join(res)