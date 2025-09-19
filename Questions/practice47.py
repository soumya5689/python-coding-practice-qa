class Solution:
    def isValid(self, str):
        stack = []
        for c in str:
            if c == '(':
                stack.append(')')
            elif c == '{':
                stack.append('}')
            elif c == '[':
                stack.append(']')
            else: 
                if not stack or stack.pop() != c:
                    return False
        return not stack
