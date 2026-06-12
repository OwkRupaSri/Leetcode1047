class Solution(object):
    def removeDuplicates(self, s):
        stack=[]
        for cur in s:
            if stack and stack[-1]==cur:
                stack.pop()
            else:
                stack.append(cur)
        return ''.join(stack)
s=input()
solution=Solution()
print(solution.removeDuplicates(s))