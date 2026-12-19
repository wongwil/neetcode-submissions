class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for c in s:
            if c != "]":
                stack.append(c)
            else:
                currString = ""
                while stack[-1] != "[":
                    currString = stack.pop() + currString

                stack.pop() # pop [

                repetition = ""
                while stack and len(stack[-1]) == 1 and ord("0") <= ord(stack[-1]) <= ord("9"):
                    repetition = stack.pop() + repetition

                for _ in range(int(repetition)):
                    stack.append(currString)


        return "".join(stack)