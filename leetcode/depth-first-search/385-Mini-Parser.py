class Solution:
    def deserialize(self, s: str) -> NestedInteger:
        if s[0] != '[':
            return NestedInteger(int(s))

        stack = []
        num = ""

        for i, ch in enumerate(s):
            if ch == '[':
                stack.append(NestedInteger())

            elif ch in ',]':
                if num:
                    stack[-1].add(NestedInteger(int(num)))
                    num = ""

                if ch == ']':
                    curr = stack.pop()
                    if stack:
                        stack[-1].add(curr)
                    else:
                        return curr

            else:
                num += ch

        return stack[0]