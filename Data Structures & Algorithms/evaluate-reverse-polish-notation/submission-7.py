class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if stack and  token == '+':
                a = stack.pop()
                b = stack.pop()
                stack.append(a + b)
            elif stack and token == '-':
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)
            elif stack and token == '*':
                a = stack.pop()
                b = stack.pop()
                stack.append(a * b)
            elif stack and token == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b / a))
            else:
                stack.append(int(token))
        return stack[-1]