class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openBracket = {"[", "{", "("}

        for bracket in s:
            if bracket in openBracket:
                stack.append(bracket)
            
            elif bracket == "]" and len(stack) > 0 and stack[-1] == '[':
                stack.pop()
            
            elif bracket == "}" and len(stack) > 0 and stack[-1] == '{':
                stack.pop()
            
            elif bracket == ")" and len(stack) > 0 and stack[-1] == '(':
                stack.pop()
            
            else:
                return False
        
        if (len(stack) > 0):
            return False
        
        return True