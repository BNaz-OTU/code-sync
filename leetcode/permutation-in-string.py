class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if (len(s1) > len(s2)):
            return False

        s1A, s2A = [0] * 26, [0] * 26

        for idx in range(len(s1)):
            charS1 = ord(s1[idx]) - ord('a')
            charS2 = ord(s2[idx]) - ord('a')
            s1A[charS1] += 1
            s2A[charS2] += 1
        
        matches = 0

        for idx in range(26):
            if (s1A[idx] == s2A[idx]):
                matches += 1

        if matches == 26:
            return True
        
        left = 0
        for right in range(len(s1), len(s2)):
            if matches == 26:
                return True

            l_char, r_char = s2[left], s2[right]
            l_idx, r_idx = ord(l_char) - ord('a'), ord(r_char) - ord('a')

            s2A[r_idx] += 1
            if (s2A[r_idx] == s1A[r_idx]):
                matches += 1
            
            elif (s2A[r_idx] == s1A[r_idx] + 1):
                matches -= 1


            s2A[l_idx] -= 1
            if (s2A[l_idx] == s1A[l_idx]):
                matches += 1
            
            elif (s2A[l_idx] == s1A[l_idx] - 1):
                matches -= 1
            
            left += 1

        return matches == 26