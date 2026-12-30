class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        
        for token in tokens:
            if token == "*":
                op1, op2 = int(stack.pop()), int(stack.pop())
                stack.append(str(op2 * op1))
            
            elif token == "+":
                op1, op2 = int(stack.pop()), int(stack.pop())
                stack.append(str(op2 + op1))
            
            elif token == "-":
                op1, op2 = int(stack.pop()), int(stack.pop())
                stack.append(str(op2 - op1))
            
            elif token == "/":
                op1, op2 = int(stack.pop()), int(stack.pop())
                div = int(op2 / op1)
                stack.append(str(div))
            
            else:
                stack.append(token)
            
        
        return int(stack[-1])