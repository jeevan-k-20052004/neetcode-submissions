class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        matching={')':'(',']':'[','}':'{'}
        for i in s:
            if i in matching:
                if not stack or stack[-1]!=matching[i]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return not  stack