class Solution:
    
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] 

        operators ={ "+" , "-" , "*", "/"}

        for token in tokens:
            if token not in operators: 
                stack.append(token)
            elif token in operators: 
                operator = token 
                number1 = int(stack[-2])
                number2 = int(stack[-1]) 
                stack = stack[:-2]
                if operator == "+":
                    stack.append(number1 + number2)
                elif operator == "-":
                    stack.append(number1 - number2)
                elif operator == "*":
                    stack.append(number1*number2)
                else: 
                    stack.append(number1 / number2)
        return int(stack[-1])
