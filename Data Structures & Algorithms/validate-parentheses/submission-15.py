class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        lst = ['[]','()','{}']
        opening = ['[','(','{']
        closing = [']',')','}']
        length = 0

        if len(s) < 2:
            return False
        if s[0] not in opening:
            return False

        for i in s:
            if i in opening:
                stack.append(i)
                length += 1
            elif stack and (i in closing) and ((stack[-1] + i) in lst):
                stack.pop()
                
            else:
                return False

        return len(stack) == 0



        
        