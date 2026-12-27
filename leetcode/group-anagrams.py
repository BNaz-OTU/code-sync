class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hashmap = {}
        final = []

        for val in strs:
            sort_word = sorted(val)
            match_word = "".join(sort_word)
            if (match_word not in hashmap):
                hashmap[match_word] = []
            
            hashmap[match_word].append(val)
        
        for v in hashmap.values():
            final.append(v)
        
        return final