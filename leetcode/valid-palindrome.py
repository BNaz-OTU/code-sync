class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        s_lower = s.lower()

        while left < right:
            if not s_lower[left].isalnum():
                left += 1
                continue
            
            elif not s_lower[right].isalnum():
                right -= 1
                continue

            if (s_lower[left] == s_lower[right]):
                left += 1
                right -= 1
            
            else:
                return False

        return True