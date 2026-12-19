class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        for s in path.split("/"):
            if not s:
                continue

            
            if s == "..":
                if stack:
                    stack.pop()
            elif s == ".":
                continue
            else:
                stack.append(s)


        return "/" + "/".join(stack)