class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        
        hashT, hashS = {}, {}

        for idx in range(len(s)):
            s_letter, t_letter = s[idx], t[idx]

            if (s_letter not in hashS):
                hashS[s_letter] = 0
            
            if (t_letter not in hashT):
                hashT[t_letter] = 0
            
            hashT[t_letter] += 1
            hashS[s_letter] += 1
        
        for key in hashT:
            if (key not in hashS or hashS[key] != hashT[key]):
                return False
        
        return True