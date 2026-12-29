class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_s = sorted(s)
        sorted_t = sorted(t)
        for s, t in zip_longest(sorted_s, sorted_t, fillvalue="-"):
            if s!=t:
                return False
        return True
        