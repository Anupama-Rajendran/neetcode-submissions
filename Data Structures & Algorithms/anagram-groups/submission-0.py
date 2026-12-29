class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = dict()
        for s in strs:
            sorted_s = "".join(sorted(s))
            if sorted_s in anagram:  
                anagram[sorted_s].append(s)
            else:
                anagram[sorted_s] = [s]
        
        return(list(anagram.values()))
