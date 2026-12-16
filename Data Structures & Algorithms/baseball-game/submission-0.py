class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for c in operations:
            if c == "+":
                b = stack[-1]
                a = stack[-2]
                stack.append(a+b)
            elif c == "D":
                stack.append(stack[-1]*2)
            elif c == "C":
                stack.pop()
            else:
                stack.append(int(c))

        res = 0

        while stack:
            res += stack.pop()

        return res