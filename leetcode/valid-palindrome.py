class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        s_low = s.lower()

        while left < right:
            lw = s_low[left]
            rw = s_low[right]

            if (not lw.isalnum()):
                left += 1
            
            elif (not rw.isalnum()):
                right -= 1
            
            elif (lw == rw):
                left += 1
                right -= 1
            
            else:
                return False
        
        return True